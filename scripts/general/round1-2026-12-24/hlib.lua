-- hlib.lua: helpers for the hunt lab. States load from bot\\states (read only); new ones save to hunt\\states.
function ck(name) savestate.load(BOT .. "states\\" .. name .. ".State") end
function r8(a) return memory.read_u8(a, "SA1 BWRAM") end
function i8(a) return memory.read_u8(a, "SA1 IRAM") end
function w8(a) return memory.read_u8(a, "WRAM") end
function ev(a) return memory.read_u8(a - 0x4000, "SA1 BWRAM") end
function evw(a, v) memory.write_u8(a - 0x4000, v, "SA1 BWRAM") end
function hexs(d, a, n) local t = memory.read_bytes_as_array(a, n, d); for i = 1, #t do t[i] = string.format("%02X", t[i]) end return table.concat(t, " ") end
