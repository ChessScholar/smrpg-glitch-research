-- harvest.lua : replay ChessScholar's movie (JP ROM, bsnes) from power-on and record everything the bot can learn from.
-- Output in bot\harvest\: timeline.csv (every 4th frame + every change), events.csv (room changes, battles,
-- story-bit changes), states\h_<frame>_<room>.State at every room entry (and every 6000 frames).
HV = ROOT .. "harvest\\"
os.execute('mkdir "' .. HV .. 'states" 2>nul')
function harvest(moviepath, maxframes)
  local ok, err = pcall(movie.play_from_start, moviepath)
  if not ok then return false, "play_from_start failed: " .. tostring(err) end
  fa_raw = emu.frameadvance
  pcall(client.speedmode, 6400); pcall(emu.limitframerate, false); pcall(client.frameskip, 9)
  if client.invisibleemulation then pcall(client.invisibleemulation, true) end
  local tl = io.open(HV .. "timeline.csv", "w"); tl:write("frame,room,x,y,z,battle,bits\n")
  local ev = io.open(HV .. "events.csv", "w"); ev:write("frame,kind,detail,room,x,y,z\n")
  local lr, lb, lbits = -1, false, -1
  local f = 0
  local buf, ebuf = {}, {}
  while true do
    emu.frameadvance(); f = emu.framecount()
    local m = movie.mode()
    if m ~= "PLAY" then ebuf[#ebuf+1] = string.format("%d,end,%s,%03X,0,0,0", f, m, room()); break end
    local r = room(); local x, y, z = pos(); local b = in_battle(); local bits = story_bits()
    if r ~= lr then
      ebuf[#ebuf+1] = string.format("%d,room,%03X>%03X,%03X,%d,%d,%d", f, lr < 0 and 0 or lr, r, r, x, y, z)
      savestate.save(HV .. "states\\h_" .. f .. "_" .. string.format("%03X", r) .. ".State")
      lr = r
    end
    if b ~= lb then ebuf[#ebuf+1] = string.format("%d,%s,%s,%03X,%d,%d,%d", f, b and "battle_start" or "battle_end", b and table.concat(battle_monsters(), " ") or "", r, x, y, z); lb = b end
    if bits ~= lbits then ebuf[#ebuf+1] = string.format("%d,story,%d>%d,%03X,%d,%d,%d", f, lbits, bits, r, x, y, z); lbits = bits end
    if f % 4 == 0 then buf[#buf+1] = string.format("%d,%03X,%d,%d,%d,%d,%d", f, r, x, y, z, b and 1 or 0, bits) end
    if f % 6000 == 0 then savestate.save(HV .. "states\\h_" .. f .. "_" .. string.format("%03X", r) .. ".State") end
    if #buf >= 2000 then tl:write(table.concat(buf, "\n") .. "\n"); buf = {} end
    if #ebuf >= 50 then ev:write(table.concat(ebuf, "\n") .. "\n"); ebuf = {} end
    if f % 1200 == 0 then heartbeat(); local p = io.open(HV .. "progress.txt", "w"); p:write(f .. " " .. string.format("%03X", r) .. "\n"); p:close(); check_abort() end
    if maxframes and f >= maxframes then break end
  end
  if #buf > 0 then tl:write(table.concat(buf, "\n") .. "\n") end
  if #ebuf > 0 then ev:write(table.concat(ebuf, "\n") .. "\n") end
  tl:close(); ev:close()
  savestate.save(HV .. "states\\h_final_" .. f .. ".State")
  pcall(movie.stop)
  if client.invisibleemulation then pcall(client.invisibleemulation, false) end
  return true, f
end
