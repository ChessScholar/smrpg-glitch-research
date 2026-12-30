-- seq 1796700027
-- Kero Sewers room 301 (route save point, ckpt_005). The pipe at cell (8,100) z15 (240 px) runs event 3125 = warp to
-- Land's End secret underground (room 401) with no flag checks. Can Mario get up there from the save block? No RAM pokes.
local function objs() local t = {} for _, o in ipairs(objects()) do t[#t + 1] = string.format("k%d(%d,%d,%d)", o.k, o.x, o.y, o.z) end return table.concat(t, " ") end
local function back_out() for i = 1, 60 do if controllable() then return true end; press("B", 2, 10) end return false end
ls("ckpt_005"); fa(5)
local x0, y0, z0 = pos()
out("start room", room(), "mario", x0, y0, z0, "objects", objs())
client.screenshot(BASE .. "shots\\e22_start.png")
-- the save block: object nearest (288,832) floating above floor 160
local bx, by, bz, bk = nil, nil, nil, nil
for _, o in ipairs(objects()) do
  if o.z >= 150 and o.z <= 200 and math.abs(o.x - 288) + math.abs(o.y - 832) < 40 then bx, by, bz, bk = o.x, o.y, o.z, o.k end
end
out("save block", bk, bx, by, bz)
local base = memorysavestate.savecorestate()

-- 1) get on top of the save block
local onblock = nil
local DIRS = {"U", "UL", "UR", "L", "R", "D", "DL", "DR"}
local OFF = {U = {0, 24}, UL = {24, 12}, UR = {-24, 12}, L = {28, 0}, R = {-28, 0}, D = {0, -24}, DL = {24, -12}, DR = {-24, -12}}
for _, d in ipairs(DIRS) do
  memorysavestate.loadcorestate(base)
  walk_to(bx + OFF[d][1], by + OFF[d][2], 0, nil, 120)
  fa(2, d .. "B"); fa(20, d); fa(10)
  local menu = not controllable()
  back_out()
  local x, y, z = pos()
  out("onto block from", d, "menu", menu, "now", x, y, z, "7052.7", flag("7052.7"))
  if z >= 172 and not onblock then onblock = memorysavestate.savecorestate(); out("ON BLOCK via", d, "z", z) end
end
if not onblock then out("never got on the block"); memorysavestate.removestate(base); return end
memorysavestate.loadcorestate(onblock)
client.screenshot(BASE .. "shots\\e22_onblock.png")

-- 2) from the block top, jump toward the z14 platform around the pipe (NW of the block)
local best, okstate = -1, nil
for _, d in ipairs({"UL", "U", "L"}) do
  for _, pre in ipairs({0, 2, 4, 6, 8, 10, 12, 14}) do
    memorysavestate.loadcorestate(onblock)
    if pre > 0 then fa(pre, d) end
    local _, _, zs = pos()
    local maxz = 0
    fa(2, d .. "B")
    for f = 1, 45 do fa(1, d); local _, _, z = pos(); if z > maxz then maxz = z end end
    fa(10)
    local x, y, z = pos()
    out("jump", d, "pre", pre, "start z", zs, "max", maxz, "end", x, y, z, "room", room())
    if z > best then best = z end
    if z >= 220 and not okstate then okstate = memorysavestate.savecorestate(); out("ON PLATFORM", d, pre, x, y, z) end
  end
end
if not okstate then out("platform not reached; best end z", best); memorysavestate.removestate(base); memorysavestate.removestate(onblock); return end
memorysavestate.loadcorestate(okstate)
client.screenshot(BASE .. "shots\\e22_platform.png")

-- 3) walk onto the pipe cell (8,100) = px (256,800)
local r = walk_to(256, 800, 0, function() return room() ~= 301 end, 200)
for i = 1, 200 do if room() ~= 301 then break end; fa(1) end
for i = 1, 300 do if controllable() then break end; fa(2) end
local x, y, z = pos()
out("after pipe:", r, "room", room(), "pos", x, y, z)
client.screenshot(BASE .. "shots\\e22_after_pipe.png")
if room() == 401 then
  ss("e22_room401")
  -- 4) through the tunnel: exit (26,80,z4) -> room 270
  local r2 = walk_to(26 * 32, 80 * 8, 0, function() return room() ~= 401 end, 400)
  for i = 1, 200 do if room() ~= 401 then break end; fa(1) end
  for i = 1, 300 do if controllable() then break end; fa(2) end
  x, y, z = pos()
  out("tunnel exit:", r2, "room", room(), "pos", x, y, z, "objects", objs())
  client.screenshot(BASE .. "shots\\e22_room270.png")
  if room() == 270 then ss("e22_room270") end
end
memorysavestate.removestate(base); memorysavestate.removestate(onblock); if okstate then memorysavestate.removestate(okstate) end
