-- progress.lua : generic "make story progress" driver (main instance). Requires core/nav/battle/run.
-- Candidates in the current room: ROM event fields, live NPC objects, exits. Each is searched for (portfolio),
-- then touched/talked to. Progress = story bits up, room change, or a battle that is fought and won.
PROG_TRIED = PROG_TRIED or {}     -- key "room|storybits|candidate" -> true
PROG_LOG = ROOT .. "logs\\progress.csv"
local function sig() return string.format("%03X|%d", room(), story_bits()) end
function candidates()
  local c, r = {}, WORLD.rooms[room()]
  local mx, my, mz = pos()
  for i, e in ipairs(r and r.ef or {}) do local x, y, z = tile2px(e.x, e.y, e.z) c[#c+1] = {id = "ef" .. e.e, x = x, y = y, z = z, kind = "event", ev = e.e} end
  for _, o in ipairs(objects()) do c[#c+1] = {id = string.format("npc%d@%d,%d", o.k, o.x // 16, o.y // 16), x = o.x, y = o.y, z = o.z, kind = o.enemy and "enemy" or "npc"} end
  for i, l in ipairs(r and r.links or {}) do local x, y, z = tile2px(l.x, l.y, l.z) c[#c+1] = {id = string.format("%s>%03X#%d", l.k, l.to, i), x = x, y = y, z = z, kind = l.k, to = l.to} end
  -- priority: event fields that set story flags, then NPCs, then unexplored exits, enemies last; nearer first
  local function pri(t)
    if t.kind == "event" then local ev = WORLD.events[t.ev] return (ev and #ev.s > 0) and 0 or 1 end
    if t.kind == "npc" then return 1 end
    if t.kind == "exit" or t.kind == "map" then return (NAV.routes[string.format("%03X>%03X", room(), t.to)] and 4 or 2) end
    return 3
  end
  table.sort(c, function(a, b) local pa, pb = pri(a), pri(b) if pa ~= pb then return pa < pb end
    return math.abs(a.x - mx) + math.abs(a.y - my) < math.abs(b.x - mx) + math.abs(b.y - my) end)
  return c
end
-- one attempt at a candidate; returns a result tag
function try_candidate(t)
  local r0, b0 = room(), story_bits()
  local near = (t.kind == "npc" or t.kind == "enemy") and 20 or 10
  local goalsrc = string.format("function() if story_bits() > %d then return true end local x, y = pos() return math.abs(x - %d) + math.abs(y - %d) <= %d end", b0, t.x, t.y, near)
  -- 1) cheap direct walk; 2) parallel search only if that fails
  local st = memorysavestate.savecorestate()
  local goal = load("return " .. goalsrc)()
  local w = walk_to(t.x, t.y, t.z, goal, 150)
  if w == "fail" then
    memorysavestate.loadcorestate(st)
    local path, tag = portfolio(t.x, t.y, t.z, nil, 300, t.kind == "enemy", goalsrc, 120)
    if not path then memorysavestate.removestate(st); return "unreachable" end
    run_moves(path); fa(10)
  end
  memorysavestate.removestate(st)
  if t.kind == "npc" and room() == r0 and not in_battle() then
    -- face the NPC and talk
    local x, y = pos(); local d = (t.x > x + 4 and "R" or (t.x < x - 4 and "L" or "")) .. ""
    local v = (t.y > y + 4 and "D" or (t.y < y - 4 and "U" or ""))
    if v .. d ~= "" then fa(3, v .. d) end
    press("A", 2, 20)
  end
  if in_battle() then BATTLE_HANDLER() end
  settle(200, "candidate")
  if room() ~= r0 then return "room" end
  if story_bits() > b0 then return "story" end
  return "nothing"
end
function progress(max_steps, stop)
  for step = 1, (max_steps or 30) do
    if stop and stop() then return true, "stop condition met" end
    settle(150, "progress")
    local tried_any = false
    for _, t in ipairs(candidates()) do
      local key = sig() .. "|" .. t.id
      if not PROG_TRIED[key] then
        PROG_TRIED[key] = true; tried_any = true
        local st0 = memorysavestate.savecorestate()
        local res = try_candidate(t)
        appendf(PROG_LOG, string.format("%d,%s,%s,%s,%03X,%d", emu.framecount(), key, t.kind, res, room(), story_bits()))
        LOG("candidate", t.id, t.kind, "->", res, "room", string.format("%03X", room()), "bits", story_bits())
        if res == "room" or res == "story" then
          memorysavestate.removestate(st0)
          CK_N = CK_N + 1; ss(string.format("ck_%04d_%03X", CK_N, room()))
          break
        else
          memorysavestate.loadcorestate(st0); memorysavestate.removestate(st0)   -- no progress: undo it
        end
      end
    end
    if not tried_any then LOG("progress: all candidates exhausted in", sig()); return false, "stuck" end
  end
  return true, "steps done"
end
