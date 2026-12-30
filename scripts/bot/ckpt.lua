-- ckpt.lua : load a 2019 practice .srm into the bot's JP ROM, boot to control, record + save state.
CKDIR = "C:\\SMRPG\\saves\\"
function load_checkpoint(fname, tag)
  client.reboot_core(); fa(20)
  local f = assert(io.open(CKDIR .. fname, "rb")); local d = f:read("a"); f:close()
  for i = 1, #d do memory.writebyte(i - 1, d:byte(i), "SA1 BWRAM") end
  fa(10)
  local ok = false
  for i = 1, 500 do
    if i % 3 == 0 then press("S", 2, 20) else press("A", 2, 20) end
    if i % 10 == 0 and room() ~= 0 and controllable() then ok = true break end
  end
  local x, y, z = pos()
  local fl = memory.read_bytes_as_array(0x3000, 0x200, "SA1 BWRAM")
  local hx = {} for i = 1, #fl do hx[i] = string.format("%02X", fl[i]) end
  ss("ckpt_" .. tag); shot("ckpt_" .. tag)
  appendf(ROOT .. "logs\\checkpoints.csv", string.format("%s,%s,%s,%03X,%d,%d,%d,%d,%s", tag, fname, tostring(ok), room(), x, y, z, emu.framecount(), table.concat(hx)))
  return ok
end
