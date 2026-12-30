-- replay.lua : drive the emulator with ChessScholar's movie inputs from any harvested state.
-- inputlog_kggg.txt = the movie's Input Log (frame n = line n of the "|..|............|" lines, 0-based).
local ORDER = {"Up", "Down", "Left", "Right", "Select", "Start", "Y", "B", "X", "A", "L", "R"}
function load_inputlog(path)
  if INLOG then return INLOG end
  INLOG = {}
  for line in io.lines(path or (ROOT .. "inputlog_kggg.txt")) do
    if line:sub(1, 1) == "|" then INLOG[#INLOG + 1] = line:sub(5, 16) end   -- 12 pad chars after "|..|"
  end
  return INLOG
end
function movie_pad(n)   -- inputs of movie frame n (0-based) as a joypad table
  local s = INLOG[n + 1]; local t = {}
  if s then for i = 1, 12 do if s:sub(i, i) ~= "." then t["P1 " .. ORDER[i]] = true end end end
  return t
end
-- play movie frames [emu.framecount(), to) ; per-frame callback cb(frame) optional (return true to stop)
function replay_to(to, cb)
  load_inputlog()
  while emu.framecount() < to do
    local f = emu.framecount()
    joypad.set(movie_pad(f)); emu.frameadvance()
    if cb and cb(f) then return f end
  end
  return emu.framecount()
end
