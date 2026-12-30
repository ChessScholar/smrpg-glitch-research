-- doortest.lua : Sunken Ship password door (room 177 = $0B1) clip search. Needs core.lua + nav.lua.
-- Door = solidity mod 6B b1 80 + tile mod 6A b1 c0, applied by the guard (event 3218) on the right password
-- or by the entrance event 3224 when $7042.6 is set. Floor trigger 3262 at (16,42) sets $7043.0 with no check.
-- Measured (seq 912 / w2 probes): open door -> Mario walks (522,382) -> (516,363) -> (516,341) -> wall (516,326).
-- Closed door -> a wall along y = 345 + (x-512)/2 for x = 505..537 (Mario slides along it); pocket at (495,336).
DT = DT or {att = 0, hits = 0, gap = 99, gappos = "-", zmax = 0, zpos = "-", phase = "idle", cells = 0}
DT_HITS = ROOT .. "logs\\doortest_hits2.txt"
function wall_y(x) return 345 + (x - 512) / 2 end
function gap_of(x, y) if x < 506 or x > 540 then return 99 end return y - wall_y(x) end
function setbit(a, b, on)
  local v = evbyte(a)
  if on then v = v | (1 << b) else v = v & (0xFF ~ (1 << b)) end
  memory.write_u8(a - 0x7000 + 0x3000, v, "SA1 BWRAM")
end
function door_flags()
  return string.format("door $7043.0=%d  opened $7042.6=%d  $7044.0=%d  KC $7058.6=%d",
    flag("7043.0"), flag("7042.6"), flag("7044.0"), flag("7058.6"))
end
function dt_overlay()
  local x, y, z = pos()
  gui.text(2, 14, string.format("PASSWORD-DOOR CLIP TEST [%s] %s", INSTANCE, DT.phase))
  gui.text(2, 26, string.format("room %03X  Mario x%d y%d z%d  gap to door %.1f", room(), x, y, z, gap_of(x, y)))
  gui.text(2, 38, string.format("attempts %d  cells %d  HITS %d", DT.att, DT.cells or 0, DT.hits))
  gui.text(2, 50, string.format("closest to door: gap %.1f at %s   highest near door: z%d at %s", DT.gap, DT.gappos, DT.zmax, DT.zpos))
  gui.text(2, 62, door_flags())
end
pcall(event.unregisterbyname, "dt_overlay")
if INSTANCE == "main" then event.onframeend(dt_overlay, "dt_overlay") end
-- definitive: trigger 3262 fired ($7043.0), KC battle started, or warped past him. "behind" = 3+ px past the wall line.
function past_door()
  local r = room()
  if r == 0xAD then return true, "warp173" end
  if r ~= 0xB1 then return false, "left" end
  if in_battle() then return true, "battle" end
  if flag("7043.0") == 1 then return true, "flag7043" end
  local x, y, z = pos()
  if x >= 506 and x <= 540 and y >= 318 and gap_of(x, y) <= -3 then return true, "behind" end
  return false
end
function hit_log(line) appendf(DT_HITS, string.format("[%s %s] %s", INSTANCE, os.date("%H:%M:%S"), line)) end
function make_closed_state()
  ls("ckpt_024"); fa(2)
  setbit(0x7042, 6, false); setbit(0x7042, 2, false); setbit(0x7043, 0, false); setbit(0x7044, 0, false)
  fa(2)
  go_room(0xB1, 6); settle(150, "pw")
  return room() == 0xB1 and flag("7043.0") == 0 and flag("7042.6") == 0
end
local function track(x, y, z)
  local g = gap_of(x, y)
  if g < DT.gap then DT.gap = g; DT.gappos = x .. "," .. y .. "," .. z end
  if x >= 498 and x <= 548 and y >= 338 and y <= 375 and z > DT.zmax then DT.zmax = z; DT.zpos = x .. "," .. y .. "," .. z end
end

------------------------------------------------------------------ Go-Explore around the door
DT_DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
ROI = ROI or {x0 = 460, x1 = 590, y0 = 318, y1 = 425}
local function cellof(x, y, z) return (x // 3) .. "," .. (y // 3) .. "," .. (z // 6) end
function dt_explore(seconds, seed, starts, pjump, maxlen)
  math.randomseed(seed); pjump = pjump or 0.4; maxlen = maxlen or 18
  if type(starts) == "string" then starts = {starts} end
  DT.phase = "go-explore #" .. seed
  local A, keys = {}, {}
  local function add(x, y, z, hist)
    if x < ROI.x0 or x > ROI.x1 or y < ROI.y0 or y > ROI.y1 then return end
    local k = cellof(x, y, z)
    if A[k] then return end
    A[k] = {st = memorysavestate.savecorestate(), hist = hist, n = 0, x = x, y = y, z = z}
    keys[#keys+1] = k; DT.cells = #keys
  end
  for _, s in ipairs(starts) do ls(s); local x, y, z = pos(); add(x, y, z, s .. ":") end
  local t0 = os.time(); local lastbeat = 0
  while os.time() - t0 < seconds do
    local tot, w = 0, {}
    for i, k in ipairs(keys) do
      local c = A[k]
      local g = gap_of(c.x, c.y); if g == 99 then g = 30 + math.min(math.abs(c.x - 506), math.abs(c.x - 540)) end
      local wi = (1 / (1 + c.n)) ^ 0.6 * (1 + 5 * math.exp(-math.abs(g) / 8) + (c.z > 0 and 2 * math.exp(-math.abs(g) / 16) or 0))
      w[i] = wi; tot = tot + wi
    end
    local r = math.random() * tot; local pick = #keys
    for i = 1, #keys do r = r - w[i]; if r <= 0 then pick = i; break end end
    local c = A[keys[pick]]; c.n = c.n + 1
    memorysavestate.loadcorestate(c.st)
    local hist = c.hist
    for s = 1, math.random(1, 3) do
      local d = DT_DIRS[math.random(#DT_DIRS)]
      local jump = math.random() < pjump
      local len = math.random(1, maxlen)
      hist = hist .. d .. (jump and "B" or "") .. len .. ","
      local stop = false
      for f = 1, len do
        joypad.set(pad((jump and f <= 2) and (d .. "B") or d)); emu.frameadvance()
        local p, why = past_door()
        local px, py, pz = pos()
        if p then
          DT.hits = DT.hits + 1
          hit_log(string.format("%s at (%d,%d,%d) gap %.1f %s | inputs: %s", why, px, py, pz, gap_of(px, py), door_flags(), hist))
          savestate.save(STATES .. "dt2_hit_" .. INSTANCE .. "_" .. DT.hits .. ".State")
          stop = true; break
        end
        if room() ~= 0xB1 then stop = true; break end
        track(px, py, pz)
      end
      if stop then break end
      local px, py, pz = pos(); add(px, py, pz, hist)
    end
    DT.att = DT.att + 1
    if os.time() - lastbeat >= 20 then lastbeat = os.time(); heartbeat(); check_abort()
      local f = io.open(ROOT .. "logs\\dt2_status_" .. INSTANCE .. ".txt", "w")
      if f then f:write(string.format("att %d cells %d hits %d gap %.1f %s zmax %d %s\n", DT.att, #keys, DT.hits, DT.gap, DT.gappos, DT.zmax, DT.zpos)); f:close() end
    end
  end
  local f = io.open(ROOT .. "logs\\dt2_cells_" .. INSTANCE .. ".csv", "w")
  for _, k in ipairs(keys) do local c = A[k]; f:write(string.format("%d,%d,%d,%d\n", c.x, c.y, c.z, c.n)); memorysavestate.removestate(c.st) end
  f:close()
  local f2 = io.open(ROOT .. "logs\\dt2_status_" .. INSTANCE .. ".txt", "w")
  if f2 then f2:write(string.format("DONE att %d cells %d hits %d gap %.1f %s zmax %d %s\n", DT.att, #keys, DT.hits, DT.gap, DT.gappos, DT.zmax, DT.zpos)); f2:close() end
  DT.phase = "done"
  return DT.hits, #keys, DT.gap
end
