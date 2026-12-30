-- seq 1796700038
-- A (vanilla): a Boo touched Mario in mid-air at z 203 (state e30_onchest, battle transition). Fight it out, then
-- see where Mario is after the battle and whether a jump works from there. B (test-only: $7076.0 star poke): ride the
-- bobbing save block (164..171) to its top, jump to the pillar (224), take the pipe, then 401 -> 270 -> 142.
local LOGF = BASE .. "e31_log.txt"
local function log(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end local s = table.concat(t, " "); out(s); appendf(LOGF, s) end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 60 do fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 3 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z end
  return pos()
end
local function ozp(k) return memory.read_u16_le(0x2000 + 0x60 * k + 4, "SA1 BWRAM") >> 4 end
local function trace(n, inputs)
  local t, lx, ly, lz, zmax = {}, nil, nil, nil, -1
  for f = 1, n do fa(1, inputs and inputs(f) or ""); local x, y, z = pos()
    if z > zmax then zmax = z end
    if x ~= lx or y ~= ly or z ~= lz then t[#t + 1] = string.format("%d:%d,%d,%d%s", f, x, y, z, in_battle() and "B" or ""); lx, ly, lz = x, y, z end end
  return table.concat(t, " "), zmax
end

-- A: post-battle state
do
  ls("e30_onchest")
  local f0 = emu.framecount()
  local x, y, z = pos()
  log("A start room", room(), "pos", x, y, z, "battle", in_battle())
  local seen = false
  for i = 1, 900 do fa(1); if in_battle() then seen = true; break end end
  log("A battle flag", seen, "after", emu.framecount() - f0, "monsters", table.concat(battle_monsters(), ","))
  while in_battle() and emu.framecount() - f0 < 15000 do press("A", 2, 10) end
  log("A battle over at", emu.framecount() - f0, "room", room(), "pos", pos())
  local S0 = memorysavestate.savecorestate()
  local tr, zmax = trace(300)
  log("A no-input trace (changes only):", tr)
  for _, t0 in ipairs({0, 4, 8, 12, 16, 20, 24, 30, 40, 50, 60, 80, 100, 130, 160, 200, 250}) do
    memorysavestate.loadcorestate(S0)
    if t0 > 0 then fa(t0) end
    local _, _, zs = pos()
    local tr2, zm = trace(60, function(f) return (f <= 2) and "B" or "" end)
    log(string.format("A B@%d: z at press %d, zmax %d | %s", t0, zs, zm, tr2))
  end
  memorysavestate.loadcorestate(S0); ss("e31_postbattle")
  client.screenshot(BASE .. "shots\\e31_postbattle.png")
end

-- B: star poke (test-only), bobbing block -> pillar -> pipe -> 401 -> 270 -> 142
ls("ckpt_005"); fa(5)
memory.write_u8(0x3076, memory.read_u8(0x3076, "SA1 BWRAM") | 1, "SA1 BWRAM")
fa(2)
fa(2, "UB"); for f = 1, 34 do fa(1, (f <= 8) and "U" or "") end
local bx, by, bz = settle_pos()
log("B on block?", bx, by, bz, "block z", ozp(9), "controllable", controllable())
if bz < 176 then return end
local onblock = memorysavestate.savecorestate()
local zs = {}
for f = 0, 69 do local _, _, z = pos(); zs[f] = z; fa(1) end
local s = {} for f = 0, 69 do s[#s + 1] = zs[f] end
log("B Mario z while standing (70 f):", table.concat(s, ","))
-- order the waits by Mario's height
local order = {} for f = 0, 69 do order[#order + 1] = f end
table.sort(order, function(a, b) if zs[a] ~= zs[b] then return zs[a] > zs[b] end return a < b end)
local pillar, tries = nil, 0
for oi = 1, 24 do
  local w = order[oi]
  for _, d in ipairs({"U", "UL", "UR", "L", "R"}) do
    for _, e in ipairs({6, 10, 14, 18, 22, 40}) do
      memorysavestate.loadcorestate(onblock)
      if w > 0 then fa(w) end
      local _, _, sz = pos()
      tries = tries + 1
      local zmax = 0
      fa(2, d .. "B"); for f = 1, 40 do fa(1, f <= e and d or ""); local _, _, z = pos(); if z > zmax then zmax = z end end
      local x, y, z = settle_pos()
      if z >= 220 and room() == 301 then
        log("B PILLAR: wait", w, "start z", sz, "dir", d, "hold", e, "->", x, y, z, "zmax", zmax)
        if not pillar then pillar = memorysavestate.savecorestate() end
      end
    end
  end
  if pillar then break end
end
log("B pillar tries", tries, "success", pillar ~= nil)
if not pillar then return end
memorysavestate.loadcorestate(pillar); ss("e31_pillar"); client.screenshot(BASE .. "shots\\e31_pillar.png")
local in401 = false
for _, d in ipairs({"UL", "L", "U", "", "DL", "UR", "R", "D", "DR"}) do
  for _, e in ipairs({4, 8, 14, 20, 40}) do
    memorysavestate.loadcorestate(pillar)
    fa(2, d .. "B"); for f = 1, 40 do fa(1, f <= e and d or ""); if room() ~= 301 then break end end
    for f = 1, 200 do if room() ~= 301 then break end; fa(1) end
    if room() ~= 301 then
      log("B pipe:", d, e, "-> room", room())
      for i = 1, 400 do if controllable() then break end; fa(2) end
      log("B now room", room(), "pos", pos())
      ss("e31_r" .. room()); client.screenshot(BASE .. "shots\\e31_r" .. room() .. ".png")
      in401 = room() == 401
      break
    end
  end
  if room() ~= 301 then break end
end
if not in401 then log("B pipe NOT entered"); return end
-- 401 -> 270 (exit at (26.5,80,z4) ~ px (832,640,64)) -> trampoline in 270 (17,103,4) ~ px (560,824,64) -> 142
local DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
local function hop(goal, tx, ty, tz, budget)
  local r0 = room()
  local archive, keys = {}, {}
  local function add(st, x, y, z) local k = string.format("%d,%d,%d", x // 8, y // 8, z // 8)
    if archive[k] then memorysavestate.removestate(st); return end
    archive[k] = {st = st, x = x, y = y, z = z, n = 0}; keys[#keys + 1] = k end
  local x0, y0, z0 = pos(); add(memorysavestate.savecorestate(), x0, y0, z0)
  local t_end, iters, done = os.clock() + budget, 0, false
  while os.clock() < t_end do
    iters = iters + 1
    local pick, pw = nil, -1e9
    for t = 1, 10 do local a = archive[keys[math.random(#keys)]]
      local dd = math.abs(a.x - tx) + math.abs(a.y - ty) + 2 * math.abs(a.z - tz)
      local wgt = -dd - a.n * 25 + math.random(120); if wgt > pw then pw = wgt; pick = a end end
    pick.n = pick.n + 1; memorysavestate.loadcorestate(pick.st)
    local d = DIRS[math.random(#DIRS)]; local len = math.random(2, 24); local jump = math.random() < 0.5; local jat = math.random(0, len)
    for f = 1, len do joypad.set(pad(d .. ((jump and (f - 1 == jat or f == jat)) and "B" or ""))); emu.frameadvance(); if room() ~= r0 then break end end
    if jump and room() == r0 then for f = 1, 30 do joypad.set(pad(d)); emu.frameadvance(); if room() ~= r0 then break end end end
    if room() == goal then
      for i = 1, 400 do if controllable() then break end; fa(2) end
      log("  hop ->", goal, "after", iters, "iters, pos", pos()); done = true; break
    end
    if room() == r0 and not in_battle() then
      local x, y, z = settle_pos()
      if controllable() then add(memorysavestate.savecorestate(), x, y, z) end
    end
  end
  for _, k in ipairs(keys) do memorysavestate.removestate(archive[k].st) end
  if not done then log("  hop to", goal, "FAILED, iters", iters, "cells", #keys) end
  return done
end
if not hop(270, 832, 640, 64, 240) then return end
ss("e31_r270"); client.screenshot(BASE .. "shots\\e31_r270.png")
if not hop(142, 560, 824, 80, 240) then return end
ss("e31_r142"); client.screenshot(BASE .. "shots\\e31_r142.png")
log("B REACHED LAND'S END room", room(), "pos", pos())
