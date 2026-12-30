-- seq 1796700032
-- real attempt, no edits. Kero Sewers: from the route save in room 301 go 301 -> 57 -> 60 -> 59, hit the Super Star
-- "?" box in room 59 ($7076.0 = star active makes the save block's event return at once), carry the star back to room 301,
-- stand on the save block (top = floor + 24 = 184 px), jump to the pipe pillar (224 px) and take the pipe (event 3125) to
-- Land's End secret underground (room 401). Movement between rooms is found by Go-Explore per hop.
local LOGF = BASE .. "e26_log.txt"
local function log(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end local s = table.concat(t, " "); out(s); appendf(LOGF, s) end
local function star() return flag("7076.0") end
local function key(x, y, z) return string.format("%d,%d,%d", x // 8, y // 8, z // 8) end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 50 do
    fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 2 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z
  end
  return pos()
end
local DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
-- Go-Explore until room() == goal. tx,ty,tz = target field (px) to bias toward. Leaves the emulator in the goal room.
local function hop(goal, tx, ty, tz, budget)
  local r0 = room()
  local archive, keys = {}, {}
  local function add(st, x, y, z, fr)
    local k = key(x, y, z)
    if archive[k] then memorysavestate.removestate(st); return end
    archive[k] = {st = st, x = x, y = y, z = z, n = 0, fr = fr}; keys[#keys + 1] = k
  end
  local x0, y0, z0 = pos()
  add(memorysavestate.savecorestate(), x0, y0, z0, 0)
  local t_end = os.clock() + budget
  local done, iters = false, 0
  while os.clock() < t_end do
    iters = iters + 1
    local pick, pw = nil, -1e9
    for t = 1, 10 do
      local a = archive[keys[math.random(#keys)]]
      local d = math.abs(a.x - tx) + math.abs(a.y - ty) + 2 * math.abs(a.z - tz)
      local w = -d - a.n * 25 + math.random(120)
      if w > pw then pw = w; pick = a end
    end
    pick.n = pick.n + 1
    memorysavestate.loadcorestate(pick.st)
    local d = DIRS[math.random(#DIRS)]; local len = math.random(2, 24)
    local jump = math.random() < 0.55; local jat = math.random(0, len)
    local fr0 = emu.framecount()
    for f = 1, len do
      joypad.set(pad(d .. ((jump and (f - 1 == jat or f == jat)) and "B" or ""))); emu.frameadvance()
      if room() ~= r0 then break end
    end
    if jump and room() == r0 then for f = 1, 30 do joypad.set(pad(d)); emu.frameadvance(); if room() ~= r0 then break end end end
    if room() == r0 then settle_pos() end
    if room() == goal then
      for i = 1, 400 do if controllable() then break end; fa(2) end
      local x, y, z = pos()
      log("  hop ->", goal, "after", iters, "iters, pos", x, y, z, "star", star(), "path frames", pick.fr + (emu.framecount() - fr0))
      done = true; break
    end
    if room() == r0 and not in_battle() and controllable() then
      local x, y, z = pos(); add(memorysavestate.savecorestate(), x, y, z, pick.fr + (emu.framecount() - fr0))
    end
  end
  -- keep the current (goal) state; free the archive
  for _, k in ipairs(keys) do memorysavestate.removestate(archive[k].st) end
  if not done then log("  hop to", goal, "FAILED after", iters, "iters, cells", #keys) end
  return done
end

ls("ckpt_005"); fa(5)
log("== e26 start room", room(), "star", star())
if not hop(57, 352, 944, 16, 150) then return end
ss("e26_r57")
if not hop(60, 64, 848, 96, 150) then return end
ss("e26_r60")
if not hop(59, 352, 432, 80, 150) then return end
ss("e26_r59")
local o = {} for _, ob in ipairs(objects()) do o[#o + 1] = string.format("k%d(%d,%d,%d)", ob.k, ob.x, ob.y, ob.z) end
log("room 59 objects", table.concat(o, " "))
client.screenshot(BASE .. "shots\\e26_r59.png")
-- find the Super Star box: Go-Explore with the goal "$7076.0 set"
do
  local r0 = room()
  local archive, keys = {}, {}
  local function add(st, x, y, z) local k = key(x, y, z); if archive[k] then memorysavestate.removestate(st); return end; archive[k] = {st = st, x = x, y = y, z = z, n = 0}; keys[#keys + 1] = k end
  local x0, y0, z0 = pos(); add(memorysavestate.savecorestate(), x0, y0, z0)
  local t_end, got = os.clock() + 150, false
  while os.clock() < t_end and not got do
    local pick, pw = nil, -1e9
    for t = 1, 10 do local a = archive[keys[math.random(#keys)]]; local d = math.abs(a.x - 992) + math.abs(a.y - 736) + 2 * math.abs(a.z - 120); local w = -d - a.n * 25 + math.random(120); if w > pw then pw = w; pick = a end end
    pick.n = pick.n + 1; memorysavestate.loadcorestate(pick.st)
    local d = DIRS[math.random(#DIRS)]; local len = math.random(2, 20); local jump = math.random() < 0.6; local jat = math.random(0, len)
    for f = 1, len do joypad.set(pad(d .. ((jump and (f - 1 == jat or f == jat)) and "B" or ""))); emu.frameadvance(); if star() == 1 then break end end
    if jump then for f = 1, 30 do joypad.set(pad(d)); emu.frameadvance(); if star() == 1 then break end end end
    if star() == 1 then got = true; break end
    if room() ~= r0 or in_battle() then goto cont end
    settle_pos()
    if controllable() then local x, y, z = pos(); add(memorysavestate.savecorestate(), x, y, z) end
    ::cont::
  end
  for _, k in ipairs(keys) do memorysavestate.removestate(archive[k].st) end
  if not got then log("star box not hit"); return end
end
local F_STAR = emu.framecount()
log("GOT STAR at frame", F_STAR, "7076.0", star())
ss("e26_star")
client.screenshot(BASE .. "shots\\e26_star.png")
-- star persistence probe: watch $7076.0 for up to 700 frames while standing still (on a copy)
do
  local s = memorysavestate.savecorestate()
  local off = nil
  for f = 1, 700 do fa(1); if star() == 0 then off = f; break end end
  log("star in-room lifetime (frames until $7076.0 clears, standing still):", off or ">700")
  memorysavestate.loadcorestate(s); memorysavestate.removestate(s)
end
-- back to 301: 59 -> 60 -> 57 -> 301
if not hop(60, 960, 784, 16, 120) then return end
log("in 60, frames since star", emu.framecount() - F_STAR, "star", star())
if not hop(57, 64, 336, 16, 120) then return end
log("in 57, frames since star", emu.framecount() - F_STAR, "star", star())
if not hop(301, 480, 832, 96, 120) then return end
log("in 301, frames since star", emu.framecount() - F_STAR, "star", star())
ss("e26_301_star")
client.screenshot(BASE .. "shots\\e26_301_star.png")
