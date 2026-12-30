-- find_reset.lua   Super Mario RPG (Japan) 1.0, BizHawk 2.11.1, core SubBSNESv115+
-- Finds the "Reset Instruction" number that cuts a save so that the game still accepts it.
-- It never edits memory. It plays your movie and then tries buttons and Resets from savestates.
--
-- How to use it
--   1. Make a movie (.bk2) that saves the game normally at the save block.
--   2. In a separate BizHawk copy: File, Movie, Play Movie, pick it. (Not inside TAStudio.)
--   3. Tools, Lua Console, open this script. It plays up to the save at full speed, then tries every Reset.
--      LOADS = put this number in the Reset Instruction column, and Reset in the same frame. Done.
--   4. Nothing loads? Set WAIT_FRAME below to a frame where Mario stands still before he jumps at the block.
--      Play the movie and run the script again. It then tries longer waits and small steps before the jump
--      and tells you what to add to your movie. One round of 64 waits takes a minute or more, and there are up to 17.

local WAIT_FRAME = 0     -- for example 17181
local FROM     = 0     -- is it the second or a later save in the movie? Then only look after this frame

local D = 'CARTRAM'
local function bytes(a, n) return memory.read_bytes_as_array(a, n, D) end
local function signed(e) e = e % 65536; if e >= 32768 then e = e - 65536 end; return e end
local function off(e) if e == 0 then return 'fits' end return string.format('%d too %s', math.abs(e), e > 0 and 'high' or 'low') end
local function menu() return memory.read_u8(0xB, 'WRAM') == 0xC3 end
-- the sum when bytes 0 to c-1 are new and the rest is old. 0 = the game accepts the file
local function sumat(new, old, c)
  local s = old[0x7FD] + 256*old[0x7FE] - 0xFFFF
  for i = 1, 0x7FC do s = s + (i <= c and new[i] or old[i]) end
  return signed(s) end

if not movie.isloaded() then print('Play your movie first (File, Movie, Play Movie), then run this again.') return end
if tastudio.engaged() then print('TAStudio is open. Export the movie as .bk2, close TAStudio, and play the .bk2.') return end
if WAIT_FRAME > 0 and emu.framecount() > WAIT_FRAME then print('The movie is already past WAIT_FRAME. Play it again from the start.') return end

-- full speed while the script works, normal speed and pause at the end
emu.limitframerate(false); client.unpause()
local function finish(msg) if msg then print(msg) end; emu.limitframerate(true); client.pause() end

-- play up to the first save, and keep the state from before the frame that writes it
print('Playing the movie up to the save...')
local st, st0, frame, slot, opened; local keys = {}
while not frame do
  if movie.mode() ~= 'PLAY' then finish('The movie ended and no save was found. Leave some blank frames after the A press.') return end
  local n = emu.framecount()
  if n == WAIT_FRAME then st0 = memorysavestate.savecorestate() end
  if st0 then keys[n] = movie.getinput(n, 1) end
  if n >= FROM and menu() and memory.read_u8(0x32, 'SA1 IRAM') > 0 then
    opened = opened or n
    local before = bytes(0, 0x2000); st = memorysavestate.savecorestate(); emu.frameadvance(); local after = bytes(0, 0x2000)
    for i = 1, 0x2000 do if before[i] ~= after[i] and (i-1) % 0x800 < 0x7FC then frame = n; slot = math.floor((i-1)/0x800) break end end
    if not frame then memorysavestate.removestate(st) end
  else opened = nil; emu.frameadvance() end end
movie.stop(false)
memorysavestate.loadcorestate(st)
local old = bytes(slot*0x800, 0x800)
print(string.format('The game saves to slot %d in frame %d. Your Reset goes in that frame. The slot %s.', slot+1, frame, old[0x7FD] == 255 and old[0x7FE] == 255 and old[0x400] == 255 and 'was never used' or 'held a file'))

-- all Resets from one state. Returns the numbers that load
local function sweep(state, quiet)
  memorysavestate.loadcorestate(state)
  for i = 1, 60 do joypad.set(i < 3 and {['P1 A']=true} or {}); emu.frameadvance() end
  local new = bytes(slot*0x800, 0x800)               -- what the finished save looks like
  local function try(n)                              -- gives the slot and the first and last place where the cut can be
    memorysavestate.loadcorestate(state)
    joypad.set({Reset=true, ['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n})
    emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''})
    local b, lo, hi = bytes(slot*0x800, 0x800), 0, 0x7FE
    for i = 1, 0x7FE do if old[i] ~= new[i] then if b[i] == new[i] then lo = i elseif hi == 0x7FE then hi = i-1 end end end
    return b, lo, hi end
  local a, z                                         -- rough steps first: where does the interesting part start and end?
  for n = 8000, 13000, 50 do local _, lo, hi = try(n); if lo < 0x3D0 then a = n elseif lo > 0x480 then z = n break end end
  if not a or not z then return {}, new end
  local good, was, from, near = {}, nil, nil, false
  local function flush(to) if was and near and not quiet then print(string.format('  %d%s  %s', from, to > from and '-'..to or '', was)) end end
  if not quiet then print('Reset Instruction, cut, sum (only the close ones):') end
  for n = a, z do
    local b, lo, hi = try(n); local e = sumat(b, b, 0); local real = lo > 0 and hi < 0x7FE
    if e == 0 and real then good[#good+1] = n; good.cut = good.cut or lo; good.swap = b[0x453] % 8 >= 4 end
    local w = string.format('cut %03X%s  %s', lo, hi > lo and string.format('-%03X', hi) or '', e == 0 and 'LOADS' or off(e))
    if w ~= was then flush(n-1); was, from, near = w, n, real and math.abs(e) < 600 end end
  flush(z); return good, new end

local function tell(good, r) print(string.format('LOADS: Reset in frame %d with Reset Instruction %d%s. Cut %03X, Swap %s.', r, good[1], #good > 1 and ' to '..good[#good] or '', good.cut, good.swap and 'on' or 'off')) end
local good, new = sweep(st)
if #good > 0 then tell(good, frame); memorysavestate.loadcorestate(st); finish() return end
print('Nothing loads with this jump. Cut 455 is '..off(sumat(new, old, 0x455))..', cut 452 is '..off(sumat(new, old, 0x452))..'.')
if not st0 then finish('Next: set WAIT_FRAME at the top of the script, play the movie from the start and run this again.') return end

-- other jumps: a small step and some waiting before WAIT_FRAME, then the same buttons as in the movie
local steps, found = {{'', 0}}, 0
for n = 1, 4 do for _, k in ipairs{'Left', 'Right', 'Down', 'Up'} do steps[#steps+1] = {k, n} end end
print('Trying other waits before frame '..WAIT_FRAME..'...')
for _, s in ipairs(steps) do
  if s[2] > 0 then print('  '..s[2]..' x '..s[1]..'...') end
  for w = 0, 63 do
    memorysavestate.loadcorestate(st0)
    for i = 1, s[2] do joypad.set({['P1 '..s[1]]=true}); emu.frameadvance() end
    for i = 1, w do joypad.set({}); emu.frameadvance() end
    for n = WAIT_FRAME, opened-1 do joypad.set(keys[n], 1); emu.frameadvance() end
    local late = 0; while not menu() and late < 30 do joypad.set({}); emu.frameadvance(); late = late + 1 end
    if menu() then
      for n = opened, frame-1 do joypad.set(keys[n], 1); emu.frameadvance() end
      local img = memory.read_bytes_as_array(0x1F800, 0x7FC, 'WRAM')     -- the save as the game has just packed it
      for c = 0x3E8, 0x470 do if sumat(img, old, c) == 0 then
        local r, now = emu.framecount(), memorysavestate.savecorestate(); local g = sweep(now, true); memorysavestate.removestate(now)
        if #g > 0 then found = found + 1
          print('Change this in your movie, in this order:')
          if late > 0 then print(string.format('  Before frame %d (the save menu opens) add %d blank frame%s.', opened, late, late > 1 and 's' or '')) end
          print(string.format('  Before frame %d add %s%d blank frames.', WAIT_FRAME, s[2] > 0 and s[2]..' x '..s[1]..' and then ' or '', w))
          print(string.format('  The A press that saves is then in frame %d.', r-1)); tell(g, r) end
        break end end end end
  if s[2] == 0 and found == 0 then print('No wait fits. Now with a small step first. This is 16 more rounds like the last one...') end
  if found > 0 then break end end
finish(found > 0 and (found > 1 and 'Done. Pick one of these '..found..'. Each was tried with a real Reset.' or 'Done. This was tried with a real Reset.') or 'Nothing found. Change something small, such as the file name, and try again.')
