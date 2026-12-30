-- seq 1796700025
-- Mario's z while standing on objects (save block k7 h7 z10; Toad k8 h7), and his jump peak from there. No pokes.
local function obj(k) for _, o in ipairs(objects()) do if o.k == k then return o.x, o.y, o.z end end end
local function trace(tag, startdir, holddir)
  local zs, maxz, rest = {}, 0, nil
  fa(2, startdir .. "B")
  for f = 1, 70 do fa(1, holddir); local _, _, z = pos(); zs[#zs + 1] = z; if z > maxz then maxz = z end end
  local x, y, z = pos(); rest = z
  -- second jump from where he stands now
  local peak2 = z
  fa(2, "B"); for f = 1, 40 do fa(1); local _, _, zz = pos(); if zz > peak2 then peak2 = zz end end
  out(tag, "landed at", x, y, "z", rest, "first max", maxz, "second jump peak", peak2, "trace", table.concat(zs, ",", 1, 40))
end
ls("e18_outside"); fa(1)
local bx, by, bz = obj(7)
out("block", bx, by, bz, "toad", obj(8))
local base = memorysavestate.savecorestate()
-- onto the save block from its right side
walk_to(bx + 28, by, 0, nil, 200)
trace("block", "L", "")
memorysavestate.loadcorestate(base)
walk_to(bx + 28, by, 0, nil, 200)
trace("block-hold", "L", "L")
memorysavestate.loadcorestate(base)
-- onto the Toad: approach and jump toward him
for _, c in ipairs({{24, 0, "L"}, {-24, 0, "R"}, {0, 12, "U"}, {16, 8, "UL"}}) do
  memorysavestate.loadcorestate(base)
  local tx, ty = obj(8)
  walk_to(tx + c[1], ty + c[2], 0, nil, 150)
  tx, ty = obj(8)
  trace("toad from " .. c[3], c[3], "")
end
memorysavestate.loadcorestate(base); memorysavestate.removestate(base)
