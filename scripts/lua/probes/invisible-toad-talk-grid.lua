-- seq 1796700019
-- precise talk detector. $70A8 = object id of the NPC whose event started (0x14 = the Pipehouse Toad).
-- A: vanilla state right after the crash (Toad invisible in the doorway). B: control with $7053.1 poked (Toad visible inside).
-- Test only: Mario's position is poked to probe a grid of spots; $70A8 is zeroed in the base copy so a new talk shows.
local function setpos(x, y) memory.write_u16_le(0x2000, x * 16, "SA1 BWRAM"); memory.write_u16_le(0x2002, y * 16, "SA1 BWRAM") end
local function a8() return memory.read_u8(0x30A8, "SA1 BWRAM") end
local DIRS = {"", "U", "UR", "R", "DR", "D", "DL", "L", "UL"}
local function toad() for _, o in ipairs(objects()) do if o.k == 7 then return o.x, o.y, o.z end end end
local function grid(tag, cx, cy, dxs, dys)
  out(tag, "base $70A8", string.format("%02X", a8()), "$70A7", string.format("%02X", memory.read_u8(0x30A7, "SA1 BWRAM")))
  memory.write_u8(0x30A8, 0, "SA1 BWRAM")
  local base = memorysavestate.savecorestate()
  local hits, tests, left, moved = {}, 0, 0, 0
  for _, dx in ipairs(dxs) do for _, dy in ipairs(dys) do
    local row = {}
    for _, d in ipairs(DIRS) do
      memorysavestate.loadcorestate(base)
      setpos(cx + dx, cy + dy); fa(1)
      if d ~= "" then fa(1, d) else fa(1) end
      fa(2)
      local r0 = room()
      local px, py = pos()
      press("A", 2, 14)
      tests = tests + 1
      if room() ~= r0 then left = left + 1; row[#row + 1] = "x"
      elseif a8() == 0x14 then hits[#hits + 1] = {dx = dx, dy = dy, d = d}; row[#row + 1] = "T"
      else row[#row + 1] = "." end
      if math.abs(px - (cx + dx)) + math.abs(py - (cy + dy)) > 3 then moved = moved + 1 end
    end
    if table.concat(row):find("[Tx]") then out(tag, string.format("d(%d,%d) at (%d,%d)", dx, dy, cx + dx, cy + dy), table.concat(row)) end
  end end
  out(tag, "tests", tests, "left room", left, "talk hits", #hits, "poke displaced", moved)
  -- verify the first hit: mash A until $7053.2 (end of event 1397)
  if #hits > 0 then
    local h = hits[1]
    memorysavestate.loadcorestate(base)
    setpos(cx + h.dx, cy + h.dy); fa(1); if h.d ~= "" then fa(1, h.d) else fa(1) end; fa(2)
    local f0 = flags_snap(); local fc = emu.framecount()
    for j = 1, 200 do press("A", 2, 14); if flag("7053.2") == 1 then break end end
    local x, y = pos()
    out(tag, "verify", h.dx, h.dy, h.d, "7053.2=", flag("7053.2"), "frames", emu.framecount() - fc, "room", room(), "pos", x, y, "diff", table.concat(flags_diff(f0, flags_snap()), " "))
    client.screenshot(BASE .. "shots\\e14_" .. tag .. "_verify.png")
  end
  memorysavestate.loadcorestate(base); memorysavestate.removestate(base)
  return hits
end
local function range(a, b, s) local t = {} for v = a, b, s do t[#t + 1] = v end return t end

-- A) vanilla
ls("e11_after_crash"); fa(3)
local tx, ty = toad()
out("A toad", tx, ty)
grid("A", tx, ty, range(-36, 36, 4), range(-18, 18, 3))

-- B) control
ls("e11_after_crash"); fa(3)
memory.write_u8(0x3053, memory.read_u8(0x3053, "SA1 BWRAM") | 0x02, "SA1 BWRAM")
walk_to(44, 140, 0, nil, 200)
for i = 1, 90 do if room() ~= 189 then break end; fa(1, "DL") end
settle(60)
for i = 1, 160 do if room() == 189 then break end; fa(1, "UR") end
fa(150); settle(60)
tx, ty = toad()
out("B toad", tx, ty)
if tx then grid("B", tx, ty, range(-36, 36, 6), range(-18, 18, 6)) end
