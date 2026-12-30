-- oracle.lua : room-independent position oracle for SMRPG (US and the JP bot ROM; the tile table,
-- solidity maps and level data are byte-identical in both).  Load after core.lua (uses room(), pos()).
--
--   dofile(ROOT .. "analysis\\oracle.lua")
--   local why, info = oracle_check()      -- nil when nothing is wrong
--
-- Facts it relies on (verified against logs\ram_open/closed_WRAM.bin):
--   * live solidity map = WRAM 0x1B000 ($7F:B000), 4193 u16 tile ids in Lazy Shell order
--     (pairs of rows: 33 cells for even orth y, 32 for odd y). NOT 0x1B200 / 0x40-byte rows.
--   * cell (x,y) centre in Mario pixel coords = (x*32 + 16*(y%2), y*8); index = 65*(y//2) + (y odd and 33 or 0) + x
--   * tile properties: 6 bytes per tile at CARTROM 0x3DC000. Floor = (b0 & 15)*16 (+8 if b0.6).
--     'solid' (b0.7) with no overhead slab (b1 & 15 == 0, b2 & 15 == 0) is a wall, EXCEPT when the quadrant flag
--     b3.7 is set: then only the quadrants in b3 bits 0-3 (N, W, E, S) are solid. 141 of the 145 such tile types
--     are partial, e.g. 0x039A (W+S solid, floor 32). Verified 2026-12-05: Mario stands at z32 in the open
--     E quadrant of 0x039A and the open S quadrant of 0x03A2 (Nimbus Land, L416). N = screen-up (smaller y).
--   * analysis\region_maps.txt: per level, '.' reachable from an entrance, 'u' enclosed but unreached,
--     'v' outside void, '#' wall (static model; scripted platforms/springs are NOT modelled).
-- Call it only while Mario is player-controlled (your controllable()); cutscenes move him through walls.

ORACLE_DIR = ORACLE_DIR or (ROOT .. "analysis\\")

ORACLE_TILE = ORACLE_TILE or {}
if not (ORACLE_TILE[0x00FF] and ORACLE_TILE[0x00FF].quad) then   -- (re)build; v1 tables had no quadrant info
  for i = 0, 1023 do
    local b = memory.read_bytes_as_array(0x3DC000 + 6 * i, 6, "CARTROM")
    local b0, b1, b2, b3 = b[1], b[2], b[3], b[4]
    local solid = (b0 & 0x80) ~= 0
    local ohz, ohh = b1 & 0x0F, b2 & 0x0F
    local block = solid and ohz == 0 and ohh == 0
    local qmode = (b3 & 0x80) ~= 0
    local quad = b3 & 0x0F                       -- 1 N, 2 W, 4 E, 8 S
    ORACLE_TILE[i] = {
      wall = block and (not qmode or quad == 0x0F),
      partial = block and qmode and quad ~= 0x0F and quad ~= 0,
      quad = quad,
      floor = (b0 & 0x0F) * 16 + (((b0 & 0x40) ~= 0) and 8 or 0),
      ceil = (ohh > 0 and ohz > 0) and ohz * 16 or nil,
    }
  end
end

-- quadrant (1 N, 2 W, 4 E, 8 S) of a pixel position inside cell (cx, cy)
function oracle_quadrant(px, py, cx, cy)
  local u, v = (px - (cx * 32 + 16 * (cy % 2))) / 16, (py - cy * 8) / 8
  if math.abs(v) >= math.abs(u) then return (v < 0) and 1 or 8 end
  return (u > 0) and 4 or 2
end

ORACLE_REGION = ORACLE_REGION or nil
function oracle_load_regions()
  ORACLE_REGION = {}
  local f = io.open(ORACLE_DIR .. "region_maps.txt", "r")
  if not f then return false end
  f:close()
  for line in io.lines(ORACLE_DIR .. "region_maps.txt") do
    local L, s = line:match("^(%d+) (%S+)$")
    if L then ORACLE_REGION[tonumber(L)] = s end
  end
  return true
end

-- nearest diamond cell for a Mario pixel position; returns index, x, y, d (d < 1 inside the diamond)
function oracle_cell(px, py)
  local bestd, bx, by = 1e9, nil, nil
  local y0 = math.floor(py / 8 + 0.5)
  for Y = y0 - 1, y0 + 1 do
    if Y >= 0 then
      local X = math.floor((px - 16 * (Y % 2)) / 32 + 0.5)
      local cx, cy = X * 32 + 16 * (Y % 2), Y * 8
      local d = math.abs(px - cx) / 16 + math.abs(py - cy) / 8
      if d < bestd then bestd, bx, by = d, X, Y end
    end
  end
  if bx == nil or bx < 0 or by > 128 then return nil end
  local idx = 65 * (by // 2) + ((by % 2 == 1) and 33 or 0) + bx
  if idx < 0 or idx >= 4193 then return nil end
  return idx, bx, by, bestd
end

function oracle_tile(idx) return memory.read_u16_le(0x1B000 + 2 * idx, "WRAM") end

-- Returns (reason, info) or nil. Reasons, strongest first:
--   "wall"        Mario's ground point is well inside a full-wall tile of the LIVE map (doors closed by mods count),
--                 or inside a solid quadrant of a partial tile
--   "below_floor" z is more than 6 px below the live tile's floor
--   "static_u"    standing in an enclosed region the static model says no entrance reaches (soft signal)
function oracle_check(px, py, pz, lvl)
  if px == nil then px, py, pz = pos() end
  lvl = lvl or room()
  local idx, cx, cy, d = oracle_cell(px, py)
  if not idx then return "grid", {x = px, y = py} end
  local t = oracle_tile(idx)
  local ti = ORACLE_TILE[t] or {}
  local info = {level = lvl, cell = idx, cx = cx, cy = cy, tile = t, x = px, y = py, z = pz, d = d}
  if ti.wall and d < 0.75 then return "wall", info end
  if ti.partial and d > 0.25 and d < 0.75 and (ti.quad & oracle_quadrant(px, py, cx, cy)) ~= 0 then
    info.quad = oracle_quadrant(px, py, cx, cy)
    return "wall", info
  end
  if ti.floor and pz + 6 < ti.floor and d < 0.75 then return "below_floor", info end
  if ORACLE_REGION == nil then oracle_load_regions() end
  local s = ORACLE_REGION and ORACLE_REGION[lvl]
  if s and d < 0.75 then
    local c = s:sub(idx + 1, idx + 1)
    if c == "u" then return "static_u", info end
  end
  return nil, info
end

function oracle_str(why, i)
  if not why then return "ok" end
  return string.format("%s L%03X cell(%d,%d) tile %04X pos(%d,%d,%d)", why, i.level or 0, i.cx or -1, i.cy or -1,
    i.tile or 0, i.x or 0, i.y or 0, i.z or 0)
end
