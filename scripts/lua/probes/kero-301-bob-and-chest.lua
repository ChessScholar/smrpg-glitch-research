-- seq 1796700037
-- room 301, vanilla (no pokes). 1: bob cycle of chest k7 / block k9 / chest k8. 2: X-menu mid-jump, then close
-- and trace. 3: chest k7 as a step from the EAST end of the z11 ledge, sweeping the bob phase. 4: if it works, chest ->
-- pillar -> pipe (room 401).
local LOGF = BASE .. "e30_log.txt"
local function log(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end local s = table.concat(t, " "); out(s); appendf(LOGF, s) end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 60 do fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 3 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z end
  return pos()
end
local function oz(k) return memory.read_u16_le(0x2000 + 0x60 * k + 4, "SA1 BWRAM") end -- 12.4
local function ozp(k) return oz(k) >> 4 end

-- 1: bob
ls("ckpt_005"); fa(5)
local base = memorysavestate.savecorestate()
do
  local seq7, seq9, seq8 = {}, {}, {}
  for f = 1, 300 do fa(1); seq7[f] = ozp(7); seq9[f] = ozp(9); seq8[f] = ozp(8) end
  local function rl(t) local o, i = {}, 1 while i <= #t do local j = i while j < #t and t[j + 1] == t[i] do j = j + 1 end o[#o + 1] = t[i] .. "x" .. (j - i + 1); i = j + 1 end return table.concat(o, " ") end
  local function mm(t) local a, b = 1e9, -1e9 for _, v in ipairs(t) do if v < a then a = v end if v > b then b = v end end return a, b end
  log("1 k7 chest z min/max", mm(seq7), "|", rl(seq7))
  log("1 k9 block z min/max", mm(seq9), "|", rl(seq9))
  log("1 k8 chest2 z min/max", mm(seq8), "|", rl(seq8))
end

-- 2: menu mid-jump
do
  memorysavestate.loadcorestate(base)
  local _, _, Z0 = pos()
  for _, k in ipairs({4, 9, 13}) do
    memorysavestate.loadcorestate(base)
    fa(2, "B"); if k > 2 then fa(k - 2) end
    fa(2, "X")
    local t1 = {} for f = 1, 40 do fa(1); local _, _, z = pos(); t1[#t1 + 1] = z - Z0 end
    local menu = memorysavestate.savecorestate()
    for _, closeb in ipairs({"B", "X"}) do
      for _, jb in ipairs({-1, 0, 6, 12, 20, 30}) do
        memorysavestate.loadcorestate(menu)
        fa(2, closeb)
        local t2, mx = {}, -99
        for f = 1, 90 do fa(1, (jb >= 0 and (f == jb + 1 or f == jb + 2)) and "B" or ""); local _, _, z = pos(); t2[#t2 + 1] = z - Z0; if z - Z0 > mx then mx = z - Z0 end end
        log(string.format("2 k=%d close %s jumpB@%d: peak %d | menu %s | after %s", k, closeb, jb, mx, table.concat(t1, ",", 30, 40), table.concat(t2, ",")))
      end
    end
    memorysavestate.removestate(menu)
  end
end

-- 3: chest from the ledge's east end
ls("e29_ledge"); fa(1)
local L0 = memorysavestate.savecorestate()
local x0, y0, z0 = pos()
log("3 ledge start", x0, y0, z0, "chest", memory.read_u16_le(0x22A0, "SA1 BWRAM") >> 4, memory.read_u16_le(0x22A2, "SA1 BWRAM") >> 4, ozp(7))
local POINTS = {{"R", 25}, {"R", 28}, {"R", 28, "U", 3}, {"R", 31, "U", 4}, {"R", 34, "U", 6}, {"R", 37, "U", 7}}
local MACROS = {}
for _, d in ipairs({"D", "DR", "R"}) do for _, e in ipairs({6, 10, 14, 18}) do MACROS[#MACROS + 1] = {{d, 1, e}} end end
MACROS[#MACROS + 1] = {{"DR", 1, 8}, {"D", 9, 16}}
MACROS[#MACROS + 1] = {{"DR", 1, 12}, {"D", 13, 18}}
MACROS[#MACROS + 1] = {{"D", 1, 8}, {"DR", 9, 16}}
local function held(m, f) for _, seg in ipairs(m) do if f >= seg[2] and f <= seg[3] then return seg[1] end end return "" end
local chest, tries, best, battles = nil, 0, {z = 0}, 0
for pi, P in ipairs(POINTS) do
  memorysavestate.loadcorestate(L0)
  fa(P[2], P[1]); if P[3] then fa(P[4], P[3]) end
  local sx, sy, sz = settle_pos()
  log("3 point", pi, "at", sx, sy, sz)
  if sz ~= 176 or in_battle() then goto np end
  do
    local S = memorysavestate.savecorestate()
    for w = 0, 60, 3 do
      for mi, m in ipairs(MACROS) do
        memorysavestate.loadcorestate(S)
        if w > 0 then fa(w) end
        if in_battle() then goto nm end
        do
          tries = tries + 1
          local cz0 = ozp(7)
          local zmax, zb = 0, nil
          fa(2, "B")
          for f = 1, 40 do fa(1, held(m, f)); local _, _, z = pos(); if z > zmax then zmax = z end; if in_battle() then zb = z; break end end
          if zb then battles = battles + 1; log("3 battle touch at z", zb, "point", pi, "w", w, "macro", mi); goto nm end
          local x, y, z = settle_pos()
          if z > best.z then best = {z = z, x = x, y = y, pi = pi, w = w, mi = mi, cz0 = cz0} end
          if z > 180 then
            log("3 REST z", z, "at", x, y, "point", pi, "w", w, "macro", mi, "chest z at jump", cz0, "now", ozp(7), "zmax", zmax)
            if not chest and z > 200 and z < 240 then chest = memorysavestate.savecorestate() end
          end
        end
        ::nm::
        if chest then break end
      end
      if chest then break end
    end
    memorysavestate.removestate(S)
  end
  ::np::
  if chest then break end
end
log("3 tries", tries, "battles", battles, "best rest z", best.z, best.x, best.y, "point", best.pi, "w", best.w, "macro", best.mi, "on chest", chest ~= nil)
if not chest then return end

-- 4: chest -> pillar -> pipe
memorysavestate.loadcorestate(chest); ss("e30_onchest"); client.screenshot(BASE .. "shots\\e30_onchest.png")
local cx, cy, cz = pos()
log("4 on chest at", cx, cy, cz, "chest obj z", ozp(7))
local pillar = nil
for _, d in ipairs({"UR", "U", "R", "UL"}) do
  for _, e in ipairs({6, 10, 14, 18, 24}) do
    memorysavestate.loadcorestate(chest)
    fa(2, "B"); for f = 1, 40 do fa(1, f <= e and d or "") end
    local x, y, z = settle_pos()
    log("4 chest jump", d, e, "->", room(), x, y, z)
    if z == 224 and room() == 301 and not pillar then pillar = memorysavestate.savecorestate(); ss("e30_pillar"); client.screenshot(BASE .. "shots\\e30_pillar.png") end
  end
end
if not pillar then return end
for _, d in ipairs({"UL", "U", "L", "UR", "R", "", "DL", "D", "DR"}) do
  for _, e in ipairs({4, 8, 14, 20, 40}) do
    memorysavestate.loadcorestate(pillar)
    fa(2, "B"); for f = 1, 40 do fa(1, f <= e and d or ""); if room() ~= 301 then break end end
    for f = 1, 200 do if room() ~= 301 then break end; fa(1) end
    local x, y, z = pos()
    if room() ~= 301 then
      log("4 PIPE", d, e, "-> room", room(), x, y, z)
      for i = 1, 400 do if controllable() then break end; fa(2) end
      ss("e30_r" .. room()); client.screenshot(BASE .. "shots\\e30_r" .. room() .. ".png")
      log("4 now in room", room(), "at", pos())
      return
    end
  end
end
log("4 pipe not entered from the pillar")
