-- scan.lua : replay a slice of ChessScholar's movie from a harvested state and log per-frame detail (parallel-friendly).
-- Writes harvest\scan_<tag>.csv : frame,room,x,y,z,i16D,w15E,battle,input  and RAM snapshots while on the world map.
function scan_slice(statefile, to, tag)
  dofile(ROOT .. "replay.lua"); load_inputlog()
  savestate.load(ROOT .. "harvest\\states\\" .. statefile)
  pcall(client.invisibleemulation, true)
  local out_ = io.open(ROOT .. "harvest\\scan_" .. tag .. ".csv", "w")
  local bin = io.open(ROOT .. "harvest\\scanmap_" .. tag .. ".bin", "wb")
  local buf = {}
  replay_to(to, function(f)
    local x, y, z = pos()
    local m = memory.read_u8(0x16D, "SA1 IRAM")
    buf[#buf+1] = string.format("%d,%03X,%d,%d,%d,%d,%d,%d,%s", f, room(), x, y, z, m, memory.read_u8(0x15E, "WRAM"), in_battle() and 1 or 0, INLOG[f + 1] or "")
    if m == 1 and f % 4 == 0 then
      local p = {f & 0xFF, (f >> 8) & 0xFF, (f >> 16) & 0xFF, 0}
      local t1 = memory.read_bytes_as_array(0, 2048, "SA1 IRAM"); local t2 = memory.read_bytes_as_array(0, 0x2000, "WRAM")
      local s = {} for i = 1, 4 do s[#s+1] = string.char(p[i]) end
      for i = 1, #t1 do s[#s+1] = string.char(t1[i]) end
      for i = 1, #t2 do s[#s+1] = string.char(t2[i]) end
      bin:write(table.concat(s))
    end
    if #buf >= 2000 then out_:write(table.concat(buf, "\n") .. "\n"); buf = {} end
    if f % 1200 == 0 then heartbeat(); check_abort() end
  end)
  if #buf > 0 then out_:write(table.concat(buf, "\n") .. "\n") end
  out_:close(); bin:close()
  pcall(client.invisibleemulation, false)
  return emu.framecount()
end
