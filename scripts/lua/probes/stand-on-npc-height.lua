-- seq 1796700022
-- how high does Mario stand on top of an NPC? Test only: drop Mario (poked x,y,z) onto NPC objects and read his z
-- after landing, plus his jump peak from there. Rooms: 189 (house objects h9) and 16 (Toad h7, save block h7).
local function setxyz(x, y, z) memory.write_u16_le(0x2000, x * 16, "SA1 BWRAM"); memory.write_u16_le(0x2002, y * 16, "SA1 BWRAM"); memory.write_u16_le(0x2004, z * 16, "SA1 BWRAM") end
local function objlist() local t = {} for _, o in ipairs(objects()) do t[#t + 1] = string.format("k%d(%d,%d,%d)", o.k, o.x, o.y, o.z) end return table.concat(t, " ") end
local function drop(tag, x, y)
  local base = memorysavestate.savecorestate()
  setxyz(x, y, 96)
  local zs = {}
  for f = 1, 60 do fa(1); local _, _, z = pos(); if f % 6 == 0 then zs[#zs + 1] = z end end
  local px, py, pz = pos()
  -- jump from there and record the peak
  local peak = pz
  fa(2, "B"); for f = 1, 40 do fa(1); local _, _, z = pos(); if z > peak then peak = z end end
  out(tag, "drop at", x, y, "-> rest", px, py, pz, "z trace", table.concat(zs, ","), "jump peak", peak)
  memorysavestate.loadcorestate(base); memorysavestate.removestate(base)
end
ls("e11_after_crash"); fa(3)
out("room", room(), "objects", objlist())
for _, o in ipairs(objects()) do if o.k >= 7 and o.k <= 10 then drop("r189 k" .. o.k, o.x, o.y) end end
drop("r189 floor", 112, 104)
-- go outside to room 16
walk_to(44, 140, 0, nil, 200)
for i = 1, 90 do if room() ~= 189 then break end; fa(1, "DL") end
settle(60)
out("room", room(), "objects", objlist())
for _, o in ipairs(objects()) do if o.k >= 7 and o.k <= 11 then drop("r16 k" .. o.k, o.x, o.y) end end
local x, y = pos(); drop("r16 floor", x, y)
