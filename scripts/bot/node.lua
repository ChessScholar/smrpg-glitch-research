-- node.lua : one BizHawk instance of the SMRPG bot ("main" or worker "wN").
-- Commands: write node_<id>\cmd.lua whose first line is "-- seq N" (N increasing). Output: out_N.txt, done.txt.
ROOT = "C:\\SMRPG\\bot\\"
INSTANCE = INSTANCE or "main"
dofile(ROOT .. "core.lua"); dofile(ROOT .. "nav.lua"); dofile(ROOT .. "battle.lua")
if INSTANCE == "main" then dofile(ROOT .. "run.lua"); dofile(ROOT .. "progress.lua") end
OUT = {}
function out(...) local t = {} for i = 1, select("#", ...) do t[#t+1] = tostring((select(i, ...))) end OUT[#OUT+1] = table.concat(t, " ") end
local function read_all(p) local f = io.open(p, "r") if not f then return nil end local s = f:read("a") f:close() return s end
local function write(p, s) local f = io.open(p, "w") f:write(s) f:close() end
local CMD = BASE .. "cmd.lua"
local last_seq = -1
do local src = read_all(CMD) if src then last_seq = tonumber(src:match("^%-%-%s*seq%s+(%d+)")) or -1 end end
STATUS = "idle"
local function run_cmd(src, seq)
  OUT = {}; STATUS = "running " .. seq; os.remove(BASE .. "abort.txt")
  client.unpause()
  local fn, err = load(src, "cmd" .. seq, "t", _G)
  local ok, e2
  if fn then ok, e2 = pcall(fn) else ok, e2 = false, err end
  client.pause()
  write(BASE .. "out_" .. seq .. ".txt", table.concat(OUT, "\n") .. "\n")
  write(BASE .. "done.txt", seq .. " " .. (ok and "ok" or ("ERR " .. tostring(e2))) .. "\n")
  STATUS = "idle (last " .. seq .. (ok and " ok" or " ERR") .. ")"
end
os.remove(BASE .. "abort.txt")
fast(true)
client.pause()
write(BASE .. "done.txt", "ready " .. last_seq .. "\n")
LOG("node up", INSTANCE); heartbeat()
local tick = 0
while true do
  tick = tick + 1
  if tick % 8 == 0 then
    local src = read_all(CMD)
    if src then
      local seq = tonumber(src:match("^%-%-%s*seq%s+(%d+)"))
      if seq and seq ~= last_seq then last_seq = seq; run_cmd(src, seq) end
    end
  end
  if tick % 300 == 0 then heartbeat() end
  gui.text(2, 2, string.format("[%s] %s  room $%03X", INSTANCE, STATUS, room()))
  emu.yield()
end
