-- run.lua : main routines (main instance only). Requires core/nav/battle.
-- workers are discovered dynamically: any node_wN whose heartbeat (alive.txt) is < 60 s old
GW_SET = {0.0, 0.05, 0.15, 0.3, 0.5, 0.8, 1.2, 2.0}
function live_workers()
  local t, now = {}, os.time()
  for i = 1, 32 do
    local f = io.open(ROOT .. "node_w" .. i .. "\\alive.txt", "r")
    if f then local s = tonumber(f:read("a")); f:close(); if s and now - s < 90 then t[#t+1] = "w" .. i end end
  end
  return t
end
local seqc = 0
local function nextseq() seqc = seqc + 1; return os.time() * 100 + (seqc % 100) end
JOBSEQ = {}
function dispatch(stname, tx, ty, tz, dest, rfile, maxexp, extra, goalsrc)
  local n = 0
  WORKERS = live_workers(); JOBSEQ = {}
  for i, w in ipairs(WORKERS) do
    local st = {gw = GW_SET[(i - 1) % #GW_SET + 1], seed = 1000 + i * 37}
    local sq = nextseq(); JOBSEQ[w] = sq
    local src = string.format([[-- seq %d
os.remove(BASE .. "abort.txt"); dofile(ROOT .. "core.lua"); dofile(ROOT .. "nav.lua")
pcall(client.speedmode, 6400); pcall(emu.limitframerate, false); pcall(client.frameskip, 9); if client.invisibleemulation then pcall(client.invisibleemulation, true) end
ls(%q)
local path, tag = nav_astar(%d, %d, %d, %s, %d, %s, {gw = %.2f, seed = %d, routefile = %q%s})
out("found", path ~= nil, tag)
]], sq, stname, tx, ty, tz, dest and tostring(dest) or "nil", maxexp, goalsrc or "nil", st.gw, st.seed, rfile, extra or "")
    local f = io.open(ROOT .. "node_" .. w .. "\\cmd.lua", "w"); f:write(src); f:close(); n = n + 1
  end
  return n
end
function stop_workers() for _, w in ipairs(WORKERS or {}) do local f = io.open(ROOT .. "node_" .. w .. "\\abort.txt", "w"); if f then f:write("x"); f:close() end end end
local function job_done(w)
  local f = io.open(ROOT .. "node_" .. w .. "\\done.txt", "r"); if not f then return false end
  local s = f:read("a"); f:close(); return tonumber(s:match("^(%d+)")) == JOBSEQ[w]
end
HOP_N = HOP_N or 0
-- portfolio search: all live workers race from the same saved state; the main instance only polls.
-- Returns the first route found, or nil once every worker has finished without one (or after timeout_s).
function portfolio(tx, ty, tz, dest, maxexp, fight, goalsrc, timeout_s)
  HOP_N = HOP_N + 1
  local rfile = string.format("r_%03X_%d_%d.txt", room(), emu.framecount(), HOP_N)
  local stname = "pf_" .. HOP_N
  ss(stname)
  local extra = fight and ", allow_battle = true, want_battle = function() return true end" or nil
  local nw = dispatch(stname, tx, ty, tz, dest, rfile, maxexp or 400, extra, goalsrc)
  LOG("portfolio", rfile, "workers", nw, "target", tx, ty, tz)
  local path, tag
  if nw == 0 then
    local o = {gw = 0.3, routefile = rfile}
    if fight then o.allow_battle = true; o.want_battle = function() return true end end
    local goal = goalsrc and load("return " .. goalsrc)() or nil
    path, tag = nav_astar(tx, ty, tz, dest, maxexp or 400, goal, o)
  else
    local t0 = os.time()
    client.pause()
    while true do
      path, tag = read_route(rfile); if path then break end
      local all = true for _, w in ipairs(WORKERS) do if not job_done(w) then all = false break end end
      if all then path, tag = read_route(rfile); break end
      if os.time() - t0 > (timeout_s or 240) then LOG("portfolio timeout"); break end
      emu.yield()
    end
    client.unpause()
    stop_workers()
  end
  ls(stname)
  nav_load()
  return path, tag
end
-- follow one link (exit/event) out of the current room; returns true when the room changed
function hop(l, opts)
  opts = opts or {}
  local r0 = room(); local x, y, z = pos()
  local key = string.format("%03X>%03X@%s", r0, l.to, cellkey(x, y, z))
  local tx, ty, tz = link_px(l)
  local route = NAV.routes[key]
  if route then
    local st = memorysavestate.savecorestate()
    run_moves(route.moves); fa(20)
    if room() ~= r0 then memorysavestate.removestate(st); route.uses = (route.uses or 0) + 1; nav_save(); LOG("hop replay ok", key); return true, "replay" end
    memorysavestate.loadcorestate(st); memorysavestate.removestate(st); LOG("hop replay failed", key)
  end
  local path, tag
  -- cheap direct walk first
  local st0 = memorysavestate.savecorestate()
  local w = walk_to(tx, ty, tz, nil, 150)
  if w == "room" then memorysavestate.removestate(st0); LOG("hop walk", key, "now", string.format("%03X", room())); return true, "walk" end
  if w == "battle" or w == "event" then memorysavestate.removestate(st0); return false, w end
  memorysavestate.loadcorestate(st0); memorysavestate.removestate(st0)
  if opts.solo then
    local st = memorysavestate.savecorestate()
    path, tag = nav_astar(tx, ty, tz, l.to, 900)
    memorysavestate.loadcorestate(st); memorysavestate.removestate(st); BT_CBFC = nil
  else
    path, tag = portfolio(tx, ty, tz, l.to, 900)
    if not path then LOG("no battle-free path; searching for the nearest fight"); path, tag = portfolio(tx, ty, tz, l.to, 600, true) end
  end
  if not path then LOG("hop search failed", key); return false, "nopath" end
  run_moves(path); fa(20)
  if tag == "room" and room() ~= r0 then NAV.routes[key] = {moves = path, uses = 0}; nav_save() end
  LOG("hop", key, "tag", tag, "now room", string.format("%03X", room()))
  return room() ~= r0, tag
end
-- travel to a room through the ROM room graph; checkpoints after each hop
CK_N = CK_N or 0
function go_room(target, maxhops)
  local fails = 0
  for i = 1, (maxhops or 40) do
    if room() == target then return true end
    settle(150, "pre-hop")
    local p = room_path(room(), target)
    if not p or #p == 0 then LOG("no room path", string.format("%03X>%03X", room(), target)); return false end
    local ok, why = hop(p[1])
    if in_battle() then BATTLE_HANDLER() end
    settle(150, "post-hop")
    CK_N = CK_N + 1; ss(string.format("ck_%04d_%03X", CK_N, room()))
    if not ok then
      if why == "event" or why == "battle" then LOG("hop hit", why, "- played it out, replanning")
      else fails = fails + 1; LOG("hop failed", why); if fails >= 2 then return false end end
    end
  end
  return room() == target
end
-- new game from power-on: mash through title, file select and intro until Mario is controllable
function boot_newgame(maxsteps)
  client.reboot_core(); fa(60)
  for i = 1, (maxsteps or 400) do
    if i % 3 == 0 then press("S", 2, 20) else press("A", 2, 20) end
    if i % 10 == 0 and room() ~= 0 and controllable() then LOG("boot: control in room", string.format("%03X", room())); return true end
  end
  return false
end
