-- seq 1796700030
-- feasibility test (test-only poke of $7076.0 = Super Star active). The save block's event 80 returns at once while
-- $7076.0 is set, so the block should become a plain platform. Can Mario then reach the pipe pillar (z14 = 224 px) in room 301?
local function objs() local t = {} for _, o in ipairs(objects()) do t[#t + 1] = string.format("k%d(%d,%d,%d)", o.k, o.x, o.y, o.z) end return table.concat(t, " ") end
ls("ckpt_005"); fa(5)
memory.write_u8(0x3076, memory.read_u8(0x3076, "SA1 BWRAM") | 1, "SA1 BWRAM")
fa(2)
local base = memorysavestate.savecorestate()
local bx, by = 288, 824
-- 1) onto the block
local onblock = nil
for _, c in ipairs({{"U", 0, 0}, {"U", 0, 4}, {"UL", 12, 2}, {"UR", -12, 2}, {"L", 24, -8}, {"R", -24, -8}, {"D", 0, -26}, {"DL", 20, -20}, {"DR", -20, -20}}) do
  memorysavestate.loadcorestate(base)
  local d = c[1]
  if c[2] ~= 0 or c[3] ~= 0 then walk_to(bx + c[2], 845 + c[3], 0, nil, 80) end
  local zmax = 0
  fa(2, d .. "B"); for f = 1, 34 do fa(1, d); local _, _, z = pos(); if z > zmax then zmax = z end end
  fa(8)
  local x, y, z = pos()
  local ctl = controllable()
  out("block try", d, c[2], c[3], "end", x, y, z, "max", zmax, "controllable", ctl, "7052.7", flag("7052.7"))
  if z >= 176 and ctl and not onblock then onblock = memorysavestate.savecorestate(); out("ON BLOCK", d, x, y, z) end
end
if not onblock then out("no block landing"); return end
memorysavestate.loadcorestate(onblock)
client.screenshot(BASE .. "shots\\e24_onblock.png")
-- 2) from the block top to the pillar
local plat = nil
for _, d in ipairs({"U", "UL", "UR", "L"}) do
  for _, pre in ipairs({{"", 0}, {"D", 2}, {"D", 4}, {"D", 6}, {"U", 2}, {"U", 4}, {"R", 3}, {"L", 3}, {"DR", 3}, {"DL", 3}}) do
    memorysavestate.loadcorestate(onblock)
    if pre[2] > 0 then fa(pre[2], pre[1]) end
    local sx, sy, sz = pos()
    local zmax = 0
    fa(2, d .. "B"); for f = 1, 40 do fa(1, d); local _, _, z = pos(); if z > zmax then zmax = z end end
    fa(8)
    local x, y, z = pos()
    out("pillar try", d, pre[1] .. pre[2], "from", sx, sy, sz, "end", x, y, z, "max", zmax)
    if z >= 224 and not plat then plat = memorysavestate.savecorestate(); out("ON PILLAR", d, pre[1] .. pre[2], x, y, z) end
  end
end
if not plat then out("pillar not reached"); return end
memorysavestate.loadcorestate(plat)
client.screenshot(BASE .. "shots\\e24_pillar.png")
-- 3) onto the pipe cell (8,100) = (256,800), z15
for _, d in ipairs({"", "UL", "L", "U", "DL", "UR", "R", "D", "DR"}) do
  memorysavestate.loadcorestate(plat)
  local r0 = room()
  fa(2, d .. "B"); for f = 1, 40 do fa(1, d); if room() ~= r0 then break end end
  for f = 1, 120 do if room() ~= r0 then break end; fa(1) end
  local x, y, z = pos()
  out("pipe try", d, "room", room(), "pos", x, y, z)
  if room() == 401 then
    for i = 1, 300 do if controllable() then break end; fa(2) end
    client.screenshot(BASE .. "shots\\e24_room401.png")
    out("REACHED ROOM 401 (Land's End secret underground)")
    break
  end
end
