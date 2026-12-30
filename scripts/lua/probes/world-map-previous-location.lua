-- seq 1796700021
-- world map "previous location" byte. Location entry copies WRAM $09F0 into $70DE, and some entry scripts pick the
-- room by $70DE (Mushroom Way 10 -> end room 205, Rose Way 18 -> room 66, Booster Pass 26 -> Area 02). $09F0 is only set when
-- travelling. Dump $09E0-$09FF from many states to see whether field/battle code leaves other values there.
local function dump(tag)
  local a = memory.read_bytes_as_array(0x09E0, 0x20, "WRAM")
  local t = {} for i = 1, #a do t[#t + 1] = string.format("%02X", a[i]) end
  out(tag, "room", string.format("%03X", room()), "09F0=", string.format("%02X", a[0x11]), "09E5=", string.format("%02X", a[0x06]), "| 09E0..", table.concat(t, " "))
end
for _, s in ipairs({"e11_after_crash", "e12_toad_done", "e12_map"}) do
  if has_state(s) then ls(s); fa(1); dump(s) end
end
for i = 0, 54 do
  local s = string.format("ckpt_%03d", i)
  if has_state(s) then ls(s); fa(1); dump(s) end
end
