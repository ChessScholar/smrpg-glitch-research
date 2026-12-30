-- core.lua : SMRPG (US) bot core for BizHawk 2.11 (bsnes SA-1). Shared by the main instance and the workers.
-- Built from the Croco 2 lab (lab.lua/nav.lua); addresses re-verified/ported for the US ROM.
ROOT = ROOT or "C:\\SMRPG\\bot\\"
INSTANCE = INSTANCE or "main"
BASE = ROOT .. "node_" .. INSTANCE .. "\\"
STATES = ROOT .. "states\\"
MEM = ROOT .. "mem\\"
for _, d in ipairs({BASE, BASE .. "shots", STATES, MEM, ROOT .. "routes", ROOT .. "logs"}) do os.execute('mkdir "' .. d .. '" 2>nul') end
dofile(ROOT .. "world_us.lua")

------------------------------------------------------------------ RAM (US, verified 2026-11-25)
function room() return memory.read_u16_le(0x30, "SA1 IRAM") end                 -- level id 0..511
function pos() return memory.read_u16_le(0x2000, "SA1 BWRAM") >> 4, memory.read_u16_le(0x2002, "SA1 BWRAM") >> 4, memory.read_u16_le(0x2004, "SA1 BWRAM") >> 4 end
function tile2px(x, y, z) return x * 32 + (y % 2) * 16, y * 8, z * 16 end
function px2tile(x, y, z) local ty = math.floor(y / 8 + 0.5) return math.floor((x - (ty % 2) * 16) / 32 + 0.5), ty, math.floor(z / 16 + 0.5) end
function seed() return memory.read_u16_le(0x2E, "SA1 IRAM") end
-- event memory $7000-$71FF = BW-RAM $3000-$31FF
function evbyte(a) return memory.read_u8(a - 0x7000 + 0x3000, "SA1 BWRAM") end
function flag(s) local a, b = s:match("(%x+)%.(%d)") return (evbyte(tonumber(a, 16)) >> tonumber(b)) & 1 end
function flags_snap() return memory.read_bytes_as_array(0x3000, 0x200, "SA1 BWRAM") end
function flags_diff(a, b) local ch = {} for i = 1, 0x200 do if a[i] ~= b[i] then ch[#ch+1] = string.format("$%04X:%02X>%02X", 0x7000 + i - 1, a[i], b[i]) end end return ch end
function flags_count(t) local n = 0 for i = 1, #t do local v = t[i] while v > 0 do n = n + (v & 1); v = v >> 1 end end return n end

------------------------------------------------------------------ mode flags (US, RAM-based; the JP code hooks do not fire on US)
-- IRAM $0042 and $0060 = 1 only in battle (0 in field and menus). IRAM $0107 = 0 only when Mario is free in the field.
BT_CBFC = nil
function in_battle() return memory.read_u8(0x42, "SA1 IRAM") == 1 and memory.read_u8(0x60, "SA1 IRAM") == 1 end
function field_free() return memory.read_u8(0x107, "SA1 IRAM") == 0 end  -- unreliable after battles; diagnostics only
function mode_str() return string.format("42=%02X 60=%02X 107=%02X 50=%02X", memory.read_u8(0x42, "SA1 IRAM"), memory.read_u8(0x60, "SA1 IRAM"), memory.read_u8(0x107, "SA1 IRAM"), memory.read_u8(0x50, "SA1 IRAM")) end
-- monster identification: battle slots $7E:FC00+0x80*k hold a copy of the ROM stat block at +0x13
if not MON_SIG then
  MON_SIG = {}
  for id = 0, 255 do
    local p = memory.read_u16_le(0x390026 + 2 * id, "CARTROM")
    local k = table.concat(memory.read_bytes_as_array(0x390000 + p, 8, "CARTROM"), ",")
    if MON_SIG[k] == nil then MON_SIG[k] = id end
  end
end
function battle_monsters()
  local t = {}
  for k = 0, 7 do
    local b = memory.read_bytes_as_array(0xFC00 + 0x80 * k + 0x13, 8, "WRAM")
    local id = MON_SIG[table.concat(b, ",")]
    if id and (b[1] + b[2] * 256) > 0 then t[#t+1] = id end
  end
  return t
end

------------------------------------------------------------------ input / emulation
local BTN = {U="Up", D="Down", L="Left", R="Right", A="A", B="B", X="X", Y="Y", S="Start", E="Select", l="L", r="R"}
function pad(str) local t = {} if str then for c in str:gmatch(".") do local n = BTN[c] if n then t["P1 " .. n] = true end end end return t end
local abort_ctr = 0
function check_abort() local f = io.open(BASE .. "abort.txt", "r") if f then f:close(); os.remove(BASE .. "abort.txt"); error("ABORTED") end end
function fa(n, str)
  for i = 1, (n or 1) do
    if str and str ~= "" then joypad.set(pad(str)) end
    if ON_FRAME then ON_FRAME() end
    emu.frameadvance()
    abort_ctr = abort_ctr + 1; if abort_ctr % 240 == 0 then check_abort() end
  end
end
function press(str, hold, rel) fa(hold or 2, str); fa(rel or 2) end
function shot(name) client.screenshot(BASE .. "shots\\" .. name .. ".png") end
function ss(name) savestate.save(STATES .. name .. ".State") end
function ls(name) savestate.load(STATES .. name .. ".State"); BT_CBFC = nil end
function has_state(name) local f = io.open(STATES .. name .. ".State", "r") if f then f:close() return true end return false end
-- max speed: unthrottled, frameskip, and (workers) no rendering at all
function fast(on)
  pcall(client.speedmode, on and 6400 or 100)
  pcall(emu.limitframerate, not on)
  pcall(client.frameskip, on and 9 or 0)
  if INSTANCE ~= "main" and client.invisibleemulation then pcall(client.invisibleemulation, on) end
end
function heartbeat() local f = io.open(BASE .. "alive.txt", "w"); if f then f:write(tostring(os.time())); f:close() end end
function appendf(path, line) local f = io.open(path, "a"); f:write(line .. "\n"); f:close() end
function LOG(...) local t = {} for i = 1, select("#", ...) do t[#t+1] = tostring((select(i, ...))) end
  local line = string.format("[%s f%d r%03X] %s", INSTANCE, emu.framecount(), room(), table.concat(t, " "))
  appendf(ROOT .. "logs\\" .. INSTANCE .. ".log", line); if OUT then OUT[#OUT+1] = line end end

------------------------------------------------------------------ control / cutscene detection
-- Mario is controllable if some d-pad input moves him differently from no input (tested on a core-state copy).
function controllable()
  if in_battle() then return false end
  local st = memorysavestate.savecorestate()
  for i = 1, 8 do emu.frameadvance() end
  local nx, ny = pos()
  local ok = false
  for _, d in ipairs({"R", "L", "U", "D"}) do
    memorysavestate.loadcorestate(st)
    for i = 1, 8 do joypad.set(pad(d)); emu.frameadvance() end
    local a, b = pos()
    if math.abs(a - nx) + math.abs(b - ny) >= 3 then ok = true; break end
  end
  memorysavestate.loadcorestate(st); memorysavestate.removestate(st)
  return ok
end
-- wait out dialog/cutscenes (advancing text with A) until Mario can move. Battles are handed to BATTLE_HANDLER.
function settle(maxtries, tag)
  local f0 = flags_snap()
  for i = 1, (maxtries or 120) do
    if in_battle() and BATTLE_HANDLER then BATTLE_HANDLER() end
    if controllable() then return true, flags_diff(f0, flags_snap()) end
    press("A", 2, 26)
  end
  return false, flags_diff(f0, flags_snap())
end
-- after a move that froze Mario: wait to see whether it was a battle (true) or a scripted event (false)
function froze_into_battle(frames)
  for i = 1, (frames or 150) do emu.frameadvance(); if in_battle() then return true end end
  return false
end

------------------------------------------------------------------ field objects (BW-RAM $2000 + 0x60*k, k=0 is Mario; FF-terminated)
function objects()
  local t = {}
  for k = 1, 27 do
    local b = 0x2000 + 0x60 * k
    local fl = memory.read_u8(b + 6, "SA1 BWRAM")
    local xr = memory.read_u16_le(b, "SA1 BWRAM")
    if xr == 0xFFFF and fl == 0xFF then break end
    local x, y, z = xr >> 4, memory.read_u16_le(b + 2, "SA1 BWRAM") >> 4, memory.read_u16_le(b + 4, "SA1 BWRAM") >> 4
    if fl ~= 0x38 and x < 2048 and y < 2048 and z < 512 then t[#t+1] = {k = k, x = x, y = y, z = z, fl = fl, enemy = (fl == 0x05)} end
  end
  return t
end
-- story progress signal: number of set bits in the event bit-flag area $7040-$70FF
function story_bits() local a = memory.read_bytes_as_array(0x3040, 0xC0, "SA1 BWRAM") return flags_count(a) end
