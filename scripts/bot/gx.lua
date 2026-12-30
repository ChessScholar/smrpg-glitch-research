-- gx.lua : generic Go-Explore search for SMRPG movement exploits (needs core.lua). Used by the Kero->Land's End test.
-- cfg = {tag, seconds, seed, starts={state names}, pjump, maxlen, roi={x0,x1,y0,y1}, target={x,y,z}, reach=px,
--        goal=function() -> bool, why , stop_rooms_ok={[room]=true}, wdist, wz, cellxy, cellz}
GX = GX or {}
local function cellof(c, x, y, z) return (x // c.cellxy) .. "," .. (y // c.cellxy) .. "," .. (z // c.cellz) end
function gx_status_line(S) return string.format("%s att %d cells %d hits %d | best z near target %d at %s | best standing z %d at %s | battles %d rooms %d frozen %d",
  S.tag, S.att, S.cells, S.hits, S.bestz, S.bestzpos, S.standz, S.standpos, S.battles, S.rooms, S.frozen) end
function gx_run(cfg)
  local c = {cellxy = cfg.cellxy or 4, cellz = cfg.cellz or 8}
  local S = {tag = cfg.tag or "gx", att = 0, cells = 0, hits = 0, bestz = -1, bestzpos = "-", standz = -1, standpos = "-", battles = 0, rooms = 0, frozen = 0}
  GX.S = S
  math.randomseed(cfg.seed or 1)
  local DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
  local roi, tgt = cfg.roi, cfg.target
  local A, keys = {}, {}
  local home = room()
  local function add(x, y, z, hist)
    if x < roi.x0 or x > roi.x1 or y < roi.y0 or y > roi.y1 then return end
    local k = cellof(c, x, y, z)
    if A[k] then return end
    A[k] = {st = memorysavestate.savecorestate(), hist = hist, n = 0, x = x, y = y, z = z}
    keys[#keys+1] = k; S.cells = #keys
  end
  for _, s in ipairs(cfg.starts) do ls(s); home = room(); local x, y, z = pos(); add(x, y, z, s .. ":") end
  local statusf = ROOT .. "logs\\gx_status_" .. S.tag .. "_" .. INSTANCE .. ".txt"
  local hitsf = ROOT .. "logs\\gx_hits_" .. S.tag .. ".txt"
  local t0, lastbeat = os.time(), 0
  local wdist, wz = cfg.wdist or 40, cfg.wz or 3
  while os.time() - t0 < cfg.seconds do
    local tot, w = 0, {}
    for i, k in ipairs(keys) do
      local e = A[k]
      local d = math.abs(e.x - tgt.x) + math.abs(e.y - tgt.y)
      local zr = math.max(0, e.z) / math.max(1, tgt.z)
      local wi = (1 / (1 + e.n)) ^ 0.6 * (1 + 3 * math.exp(-d / wdist)) * (1 + wz * zr * zr)
      w[i] = wi; tot = tot + wi
    end
    local r = math.random() * tot; local pick = #keys
    for i = 1, #keys do r = r - w[i]; if r <= 0 then pick = i; break end end
    local e = A[keys[pick]]; e.n = e.n + 1
    memorysavestate.loadcorestate(e.st)
    local hist = e.hist
    local zhist = {}
    for s = 1, math.random(1, 3) do
      local d = DIRS[math.random(#DIRS)]
      local jump = math.random() < (cfg.pjump or 0.4)
      local len = math.random(1, cfg.maxlen or 18)
      hist = hist .. d .. (jump and "B" or "") .. len .. ","
      local stop = false
      local sx, sy, sz = pos()
      for f = 1, len do
        joypad.set(pad((jump and f <= 2) and (d .. "B") or d)); emu.frameadvance()
        if cfg.goal() then
          S.hits = S.hits + 1
          local px, py, pz = pos()
          appendf(hitsf, string.format("[%s %s] HIT %s room %03X pos %d,%d,%d | inputs: %s", INSTANCE, os.date("%H:%M:%S"), cfg.why and cfg.why() or "", room(), px, py, pz, hist))
          savestate.save(STATES .. "gx_hit_" .. S.tag .. "_" .. INSTANCE .. "_" .. S.hits .. ".State")
          stop = true; break
        end
        if room() ~= home then S.rooms = S.rooms + 1; stop = true; break end
        if in_battle() then S.battles = S.battles + 1; stop = true; break end
        local px, py, pz = pos()
        zhist[#zhist+1] = pz
        local d2 = math.abs(px - tgt.x) + math.abs(py - tgt.y)
        if d2 <= (cfg.reach or 48) and pz > S.bestz then S.bestz = pz; S.bestzpos = px .. "," .. py .. "," .. pz end
      end
      if stop then break end
      local px, py, pz = pos()
      local n = #zhist
      if n >= 3 and zhist[n] == zhist[n-1] and zhist[n-1] == zhist[n-2] and pz > S.standz then S.standz = pz; S.standpos = px .. "," .. py .. "," .. pz end
      if d ~= "" and px == sx and py == sy and pz == sz and len >= 6 then S.frozen = S.frozen + 1; e.n = e.n + 25 end
      add(px, py, pz, hist)
    end
    S.att = S.att + 1
    if os.time() - lastbeat >= 20 then lastbeat = os.time(); heartbeat(); check_abort()
      local f = io.open(statusf, "w"); if f then f:write(gx_status_line(S) .. "\n"); f:close() end
    end
  end
  local f = io.open(ROOT .. "logs\\gx_cells_" .. S.tag .. "_" .. INSTANCE .. ".csv", "w")
  for _, k in ipairs(keys) do local e = A[k]; f:write(string.format("%d,%d,%d,%d\n", e.x, e.y, e.z, e.n)); memorysavestate.removestate(e.st) end
  f:close()
  local f2 = io.open(statusf, "w"); if f2 then f2:write("DONE " .. gx_status_line(S) .. "\n"); f2:close() end
  return S
end
if INSTANCE == "main" then
  pcall(event.unregisterbyname, "gx_overlay")
  event.onframeend(function()
    local S = GX.S; if not S then return end
    local x, y, z = pos()
    gui.text(2, 14, string.format("GO-EXPLORE [%s] %s  room %03X  Mario x%d y%d z%d", INSTANCE, S.tag, room(), x, y, z))
    gui.text(2, 26, string.format("attempts %d  cells %d  HITS %d  battles %d", S.att, S.cells, S.hits, S.battles))
    gui.text(2, 38, string.format("best z near target %d (%s)  best standing z %d (%s)", S.bestz, S.bestzpos, S.standz, S.standpos))
  end, "gx_overlay")
end
