-- seq 1796700034
-- mechanic check (test-only poke of $7076.0 = Super Star active, everything else vanilla). Land on the save block
-- (walk up, then jump: the block top is floor + 24 = 184 px), jump from it to the pipe pillar (224 px), take the pipe.
local function objs() local t = {} for _, o in ipairs(objects()) do t[#t + 1] = string.format("k%d(%d,%d,%d)", o.k, o.x, o.y, o.z) end return table.concat(t, " ") end
local function settle() local lx, ly, lz, s = -1, -1, -1, 0 for f = 1, 60 do fa(1) local x, y, z = pos() if x == lx and y == ly and z == lz then s = s + 1 if s >= 3 then break end else s = 0 end lx, ly, lz = x, y, z end return pos() end
ls("ckpt_005"); fa(5)
memory.write_u8(0x3076, memory.read_u8(0x3076, "SA1 BWRAM") | 1, "SA1 BWRAM")
fa(2)
local base = memorysavestate.savecorestate()
local onblock = nil
for pre = 0, 14 do
  for _, jd in ipairs({"U", ""}) do
    memorysavestate.loadcorestate(base)
    if pre > 0 then fa(pre, "U") end
    fa(2, jd .. "B"); for f = 1, 30 do fa(1, jd) end
    local x, y, z = settle()
    local ok = controllable()
    if z >= 180 then out("block landing: pre U", pre, "jump dir", jd, "->", x, y, z, "controllable", ok) end
    if z >= 180 and ok and not onblock then onblock = memorysavestate.savecorestate() end
  end
end
if not onblock then out("no block landing"); return end
memorysavestate.loadcorestate(onblock)
local bx, by, bz = pos()
out("ON BLOCK at", bx, by, bz, "7052.7", flag("7052.7"))
client.screenshot(BASE .. "shots\\e28_onblock.png")
local plat = nil
local tries = 0
for _, d in ipairs({"U", "UL", "UR", "L", "R"}) do
  for _, pre in ipairs({{"", 0}, {"U", 1}, {"U", 2}, {"U", 3}, {"U", 4}, {"U", 5}, {"U", 6}, {"D", 1}, {"D", 2}, {"D", 3}, {"D", 4}, {"L", 2}, {"L", 4}, {"R", 2}, {"R", 4}, {"UL", 2}, {"UL", 4}, {"UR", 2}, {"UR", 4}, {"DL", 2}, {"DR", 2}}) do
    for _, jd in ipairs({0, 1, 2, 3}) do
      memorysavestate.loadcorestate(onblock)
      if pre[2] > 0 then fa(pre[2], pre[1]) end
      local sx, sy, sz = pos()
      if sz < 180 then goto nxt end
      tries = tries + 1
      local zmax = 0
      fa(2, d .. "B")
      for f = 1, 40 do fa(1, (f > jd) and d or ""); local _, _, z = pos(); if z > zmax then zmax = z end end
      do
        local x, y, z = settle()
        if z >= 220 then out("PILLAR:", d, pre[1] .. pre[2], "delay", jd, "from", sx, sy, sz, "->", x, y, z, "max", zmax)
          if not plat then plat = memorysavestate.savecorestate() end
        end
      end
      ::nxt::
    end
  end
end
out("pillar tries", tries, "success", plat ~= nil)
if not plat then return end
memorysavestate.loadcorestate(plat)
client.screenshot(BASE .. "shots\\e28_pillar.png")
for _, d in ipairs({"UL", "L", "U", "", "DL", "UR", "R", "D", "DR"}) do
  memorysavestate.loadcorestate(plat)
  local r0 = room()
  fa(2, d .. "B"); for f = 1, 40 do fa(1, d); if room() ~= r0 then break end end
  for f = 1, 150 do if room() ~= r0 then break end; fa(1) end
  local x, y, z = pos()
  out("pipe try", d, "room", room(), "pos", x, y, z)
  if room() == 401 then
    for i = 1, 300 do if controllable() then break end; fa(2) end
    client.screenshot(BASE .. "shots\\e28_room401.png")
    ss("e28_room401")
    out("REACHED ROOM 401")
    break
  end
end
