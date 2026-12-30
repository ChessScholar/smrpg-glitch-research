-- seq 1796700020
-- is an invisible NPC talkable at all? Vanilla post-crash state, but (test only) the invisible Toad (obj k7)
-- is moved to open floor (112,104). Then a talk grid with the $70A8 detector. Then the same with bit 7 of the
-- object's byte 7 set (0x41 invisible vs 0xA5 visible in the control) to see whether that bit gates talking.
local function setpos(x, y) memory.write_u16_le(0x2000, x * 16, "SA1 BWRAM"); memory.write_u16_le(0x2002, y * 16, "SA1 BWRAM") end
local function a8() return memory.read_u8(0x30A8, "SA1 BWRAM") end
local T = 0x2000 + 0x60 * 7
local DIRS = {"", "U", "UR", "R", "DR", "D", "DL", "L", "UL"}
local function range(a, b, s) local t = {} for v = a, b, s do t[#t + 1] = v end return t end
local function grid(tag, cx, cy, dxs, dys)
  memory.write_u8(0x30A8, 0, "SA1 BWRAM")
  local base = memorysavestate.savecorestate()
  local hits, tests = 0, 0
  for _, dx in ipairs(dxs) do for _, dy in ipairs(dys) do
    local row = {}
    for _, d in ipairs(DIRS) do
      memorysavestate.loadcorestate(base)
      setpos(cx + dx, cy + dy); fa(1)
      if d ~= "" then fa(1, d) else fa(1) end
      fa(2)
      press("A", 2, 14)
      tests = tests + 1
      if a8() == 0x14 then hits = hits + 1; row[#row + 1] = "T" else row[#row + 1] = "." end
    end
    if table.concat(row):find("T") then out(tag, string.format("d(%d,%d)", dx, dy), table.concat(row)) end
  end end
  out(tag, "tests", tests, "talk hits", hits)
  memorysavestate.loadcorestate(base); memorysavestate.removestate(base)
  return hits
end

ls("e11_after_crash"); fa(3)
memory.write_u16_le(T, 112 * 16, "SA1 BWRAM"); memory.write_u16_le(T + 2, 104 * 16, "SA1 BWRAM")
fa(2)
local o = {} for _, ob in ipairs(objects()) do o[#o + 1] = string.format("k%d(%d,%d)", ob.k, ob.x, ob.y) end
out("objects after move:", table.concat(o, " "), "byte7", string.format("%02X", memory.read_u8(T + 7, "SA1 BWRAM")))
client.screenshot(BASE .. "shots\\e15_moved.png")
local h1 = grid("INVIS", 112, 104, range(-24, 24, 4), range(-12, 12, 3))

ls("e11_after_crash"); fa(3)
memory.write_u16_le(T, 112 * 16, "SA1 BWRAM"); memory.write_u16_le(T + 2, 104 * 16, "SA1 BWRAM")
memory.write_u8(T + 7, memory.read_u8(T + 7, "SA1 BWRAM") | 0x80, "SA1 BWRAM")
fa(2)
out("byte7 now", string.format("%02X", memory.read_u8(T + 7, "SA1 BWRAM")))
client.screenshot(BASE .. "shots\\e15_moved_b7.png")
local h2 = grid("B7", 112, 104, range(-24, 24, 4), range(-12, 12, 3))
out("summary invisible-moved hits", h1, "with byte7.7 set hits", h2)
