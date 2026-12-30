-- seq 1796700036
-- room 301 (ckpt_005, vanilla, no pokes in A/B). A: X-menu during a jump. B: use chest k7 (224,824,z206) as a
-- step: floor -> z11 ledge (176) -> chest top -> pillar (224) -> pipe. C (test-only diagnostic, only if B fails): lower
-- the chest's z to read its stand-on height offset.
local LOGF = BASE .. "e29_log.txt"
local function log(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end local s = table.concat(t, " "); out(s); appendf(LOGF, s) end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 60 do fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 3 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z end
  return pos()
end
local function objs() local t = {} for _, o in ipairs(objects()) do t[#t + 1] = string.format("k%d(%d,%d,%d)", o.k, o.x, o.y, o.z) end return table.concat(t, " ") end

ls("ckpt_005"); fa(5)
local base = memorysavestate.savecorestate()
log("== e29 start room", room(), "pos", pos(), "objs", objs())

-- A: menu during a jump
do
  local _, _, Z0 = pos()
  for _, k in ipairs({2, 6, 10, 13, 16, 20, 24}) do
    memorysavestate.loadcorestate(base)
    fa(2, "B"); if k > 2 then fa(k - 2) end
    local _, _, zk = pos()
    fa(2, "X"); fa(4)
    local opened = not controllable()
    local zm, zc, presses = -1, -1, 0
    if opened then
      fa(26); local _, _, z = pos(); zm = z
      for i = 1, 15 do fa(2, "B"); fa(8); presses = i; if controllable() then break end end
      local _, _, z2 = pos(); zc = z2
    end
    local t, mx = {}, -99
    for f = 1, 60 do fa(1); local _, _, z = pos(); t[#t + 1] = z - Z0; if z - Z0 > mx then mx = z - Z0 end end
    log(string.format("A k=%d opened=%s z@k %d menu %d close %d (B x%d) peak-after %d | %s", k, tostring(opened), zk - Z0, zm - Z0, zc - Z0, presses, mx, table.concat(t, ",", 1, 40)))
  end
end

-- B1: reach the z11 ledge (cells (6,101) (208,808) / (6,102) (192,816), 176 px)
local function on_ledge(x, y, z) return z == 176 and x >= 176 and x <= 232 and y >= 796 and y <= 828 end
local DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
local ledge = nil
do
  memorysavestate.loadcorestate(base)
  local archive, keys = {}, {}
  local function add(st, x, y, z) local k = string.format("%d,%d,%d", x // 6, y // 6, z // 8)
    if archive[k] then memorysavestate.removestate(st); return end
    archive[k] = {st = st, x = x, y = y, z = z, n = 0}; keys[#keys + 1] = k end
  local x0, y0, z0 = pos(); add(memorysavestate.savecorestate(), x0, y0, z0)
  local t_end, iters = os.clock() + 150, 0
  while os.clock() < t_end do
    iters = iters + 1
    local pick, pw = nil, -1e9
    for t = 1, 10 do local a = archive[keys[math.random(#keys)]]
      local d = math.abs(a.x - 200) + math.abs(a.y - 812) + 3 * math.abs(a.z - 176)
      local w = -d - a.n * 20 + math.random(100); if w > pw then pw = w; pick = a end end
    pick.n = pick.n + 1; memorysavestate.loadcorestate(pick.st)
    local d = DIRS[math.random(#DIRS)]; local len = math.random(2, 20); local jump = math.random() < 0.6; local jat = math.random(0, len)
    for f = 1, len do joypad.set(pad(d .. ((jump and (f - 1 == jat or f == jat)) and "B" or ""))); emu.frameadvance() end
    if jump then local d2 = DIRS[math.random(#DIRS)]; local h = math.random(0, 30) for f = 1, 30 do joypad.set(pad(f <= h and d2 or "")); emu.frameadvance() end end
    if room() ~= 301 or in_battle() then goto cont end
    do
      local x, y, z = settle_pos()
      if not controllable() then goto cont end
      if on_ledge(x, y, z) then ledge = memorysavestate.savecorestate(); log("B1 ledge reached after", iters, "iters at", x, y, z); break end
      add(memorysavestate.savecorestate(), x, y, z)
    end
    ::cont::
  end
  local best = 0 for _, k in ipairs(keys) do if archive[k].z > best then best = archive[k].z end; memorysavestate.removestate(archive[k].st) end
  if not ledge then log("B1 ledge NOT reached, iters", iters, "cells", #keys, "max z", best) end
end
if not ledge then return end
memorysavestate.loadcorestate(ledge); ss("e29_ledge")
log("ledge objs", objs())
client.screenshot(BASE .. "shots\\e29_ledge.png")

-- B2: from the ledge, jump onto the chest. Record every resting z > 176.
local chest, tries, best = nil, 0, {z = 0}
local PRE = {{"", 0}}
for _, p in ipairs({"U", "D", "L", "R", "UL", "UR", "DL", "DR"}) do PRE[#PRE + 1] = {p, 2}; PRE[#PRE + 1] = {p, 6}; PRE[#PRE + 1] = {p, 10} end
for _, pre in ipairs(PRE) do
  memorysavestate.loadcorestate(ledge)
  if pre[2] > 0 then fa(pre[2], pre[1]) end
  local sx, sy, sz = settle_pos()
  if sz ~= 176 then goto nextpre end
  do
    local start = memorysavestate.savecorestate()
    for _, d in ipairs({"R", "DR", "D", "UR"}) do
      for s = 1, 13, 2 do
        for _, e in ipairs({6, 12, 18, 40}) do
          memorysavestate.loadcorestate(start)
          tries = tries + 1
          local zmax = 0
          fa(2, "B")
          for f = 1, 40 do fa(1, (f >= s and f <= s + e) and d or ""); local _, _, z = pos(); if z > zmax then zmax = z end end
          local x, y, z = settle_pos()
          if z > 176 and z ~= 224 then
            log("B2 REST z", z, "at", x, y, "| pre", pre[1] .. pre[2], "from", sx, sy, "dir", d, "s", s, "e", e, "zmax", zmax)
            if not chest and z > 200 then chest = memorysavestate.savecorestate() end
          end
          if z > best.z then best = {z = z, x = x, y = y, d = d, s = s, e = e, pre = pre[1] .. pre[2], zmax = zmax} end
        end
      end
    end
    memorysavestate.removestate(start)
  end
  ::nextpre::
end
log("B2 tries", tries, "best rest z", best.z, best.x, best.y, best.pre, best.d, best.s, best.e, "zmax", best.zmax, "on chest", chest ~= nil)

if chest then
  memorysavestate.loadcorestate(chest); ss("e29_onchest")
  client.screenshot(BASE .. "shots\\e29_onchest.png")
  -- B3: chest top -> pillar / pipe
  local done = false
  for _, d in ipairs({"U", "UL", "UR", "R", "L", ""}) do
    for _, e in ipairs({8, 14, 20, 40}) do
      memorysavestate.loadcorestate(chest)
      fa(2, "B"); for f = 1, 40 do fa(1, f <= e and d or ""); if room() ~= 301 then break end end
      local x, y, z = settle_pos()
      log("B3 from chest", d, e, "-> room", room(), x, y, z)
      if room() == 401 or z >= 224 then
        local tag = room() == 401 and "e29_r401" or "e29_pillar"
        ss(tag); client.screenshot(BASE .. "shots\\" .. tag .. ".png")
        if room() == 401 then done = true; break end
      end
    end
    if done then break end
  end
  return
end

-- C: test-only diagnostic: chest stand-on height. Lower chest k7 by 16 and 32 px and retry the ledge jumps.
for _, drop in ipairs({16, 32}) do
  local hit = nil
  for _, pre in ipairs(PRE) do
    memorysavestate.loadcorestate(ledge)
    local zr = memory.read_u16_le(0x22A4, "SA1 BWRAM")
    memory.write_u16_le(0x22A4, zr - drop * 16, "SA1 BWRAM")
    fa(2)
    if pre[2] > 0 then fa(pre[2], pre[1]) end
    local sx, sy, sz = settle_pos()
    if sz ~= 176 then goto np2 end
    for _, d in ipairs({"R", "DR", "D"}) do
      for s = 1, 9, 4 do
        local st = memorysavestate.savecorestate()
        fa(2, "B"); for f = 1, 40 do fa(1, (f >= s) and d or "") end
        local x, y, z = settle_pos()
        local cz = memory.read_u16_le(0x22A4, "SA1 BWRAM") >> 4
        if z > 176 then hit = string.format("C drop %d: Mario rests at z %d (chest z now %d) -> stand offset %d, real top = %d", drop, z, cz, z - cz, 206 + z - cz) end
        memorysavestate.loadcorestate(st); memorysavestate.removestate(st)
        if hit then break end
      end
      if hit then break end
    end
    ::np2::
    if hit then break end
  end
  log(hit or ("C drop " .. drop .. ": no landing"))
end
