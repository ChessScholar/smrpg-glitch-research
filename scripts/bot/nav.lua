-- nav.lua : learning navigator (generalized from the Croco lab). Requires core.lua.
-- Memory (per instance, merged on load): mem\nav_<INSTANCE>.lua
--   routes["RRR>DDD@cell"]  verified input sequences room->room (keyed by start cell too)
--   trans[room][cell][move]  learned outcome of a move from an 8px cell {dx,dy,dz,n,blocked,battle,room}
--   stats[room][move]        usefulness prior per room
--   danger[room][cell]       cells where touching an enemy started a battle
local function ser(v, ind)
  ind = ind or ""
  if type(v) == "table" then
    local parts = {}
    for k, x in pairs(v) do
      local ks = type(k) == "number" and ("[" .. k .. "]") or ("[" .. string.format("%q", k) .. "]")
      parts[#parts+1] = ind .. " " .. ks .. "=" .. ser(x, ind .. " ")
    end
    return "{\n" .. table.concat(parts, ",\n") .. "\n" .. ind .. "}"
  elseif type(v) == "string" then return string.format("%q", v) else return tostring(v) end
end
NODES = {"main"} for i = 1, 32 do NODES[#NODES+1] = "w" .. i end
local function merge(dst, src)
  for k, v in pairs(src) do
    if type(v) == "table" and type(dst[k]) == "table" and not v.moves and not v.n then merge(dst[k], v)
    elseif dst[k] == nil or (type(v) == "table" and type(dst[k]) == "table" and (v.n or 0) > (dst[k].n or 0)) then dst[k] = v end
  end
end
function nav_load()
  NAV = {routes = {}, trans = {}, stats = {}, danger = {}}
  for _, n in ipairs(NODES) do
    local p = MEM .. "nav_" .. n .. ".lua"
    local f = io.open(p, "r")
    if f then f:close(); local ok, t = pcall(dofile, p); if ok and type(t) == "table" then merge(NAV, t) end end
  end
end
function nav_save() local f = io.open(MEM .. "nav_" .. INSTANCE .. ".lua", "w"); f:write("return " .. ser(NAV) .. "\n"); f:close() end
nav_load()
local function rk(r) return string.format("%03X", r) end
function cellkey(x, y, z) return (x // 8) .. "," .. (y // 8) .. "," .. (z // 8) end
function learn(r, cell, mv, dx, dy, dz, battle, newroom, prog)
  local R = rk(r)
  NAV.trans[R] = NAV.trans[R] or {}; NAV.trans[R][cell] = NAV.trans[R][cell] or {}
  local t = NAV.trans[R][cell][mv] or {n = 0}
  t.n = t.n + 1; t.dx, t.dy, t.dz = dx, dy, dz
  t.blocked = (math.abs(dx) + math.abs(dy) + math.abs(dz) < 3) and not newroom and not battle
  if battle then t.battle = true; NAV.danger[R] = NAV.danger[R] or {}; NAV.danger[R][cell] = true end
  if newroom then t.room = newroom end
  NAV.trans[R][cell][mv] = t
  NAV.stats[R] = NAV.stats[R] or {}
  local s = NAV.stats[R][mv] or {n = 0, disp = 0, prog = 0}
  s.n = s.n + 1; s.disp = s.disp + math.abs(dx) + math.abs(dy) + math.abs(dz); s.prog = s.prog + (prog or 0)
  NAV.stats[R][mv] = s
end
function ordered_moves(r, moves, jitter)
  local S = NAV.stats[rk(r)] or {}
  local list = {}
  for _, m in ipairs(moves) do
    local s = S[m[1] .. ":" .. m[2]]
    local score = s and (s.prog / s.n + 0.1 * s.disp / s.n) or 5
    if jitter and jitter > 0 then score = score + math.random() * jitter end
    list[#list+1] = {m = m, score = score}
  end
  table.sort(list, function(a, b) return a.score > b.score end)
  local o = {} for i, v in ipairs(list) do o[i] = v.m end
  return o
end
NAV_MOVES = {{"U",10},{"D",10},{"L",10},{"R",10},{"UL",10},{"UR",10},{"DL",10},{"DR",10},
             {"UB",22},{"DB",22},{"LB",22},{"RB",22},{"ULB",22},{"URB",22},{"DLB",22},{"DRB",22}}

-- Learning A* over emulator core states. Goal: reach room `dest`, or goal() true, or an event freeze (cutscene).
-- Returns path (list of {move, frames}) and a result tag: "room" | "goal" | "event" | nil
function nav_astar(tx, ty, tz, dest, maxexp, goal, opts)
  opts = opts or {}
  local GW = opts.gw or 0.3
  if opts.seed then math.randomseed(opts.seed) end
  local r0 = room(); local R = rk(r0)
  local function h(x, y, z) return math.abs(tx - x) + math.abs(ty - y) + 2 * math.abs(tz - z) end
  local x, y, z = pos()
  local open = {{st = memorysavestate.savecorestate(), path = {}, g = 0, hh = h(x, y, z), cell = cellkey(x, y, z), x = x, y = y, z = z}}
  local seen = {[open[1].cell] = true}
  local exp, best, found, tag = 0, open[1].hh, nil, nil
  if client.invisibleemulation then client.invisibleemulation(true) end
  local function done_path(node, m) local p = {} for i, v in ipairs(node.path) do p[i] = v end if m then p[#p+1] = m end return p end
  while #open > 0 and exp < (maxexp or 600) and not found do
    local bi = 1 for i = 2, #open do if open[i].g * GW + open[i].hh < open[bi].g * GW + open[bi].hh then bi = i end end
    local node = table.remove(open, bi)
    local moved_any, tried = false, {}
    for _, m in ipairs(ordered_moves(r0, NAV_MOVES, opts.seed and 12 or 0)) do
      local mk = m[1] .. ":" .. m[2]
      local known = NAV.trans[R] and NAV.trans[R][node.cell] and NAV.trans[R][node.cell][mk]
      local skip = known and (known.blocked or known.battle) and not opts.allow_battle
      if known and not skip and not known.room and not known.blocked and not known.battle then
        if seen[cellkey(node.x + known.dx, node.y + known.dy, node.z + known.dz)] then skip = true end
      end
      if not skip then
        memorysavestate.loadcorestate(node.st); BT_CBFC = nil
        for f = 1, m[2] do joypad.set(pad(m[1])); emu.frameadvance() end
        for f = 1, 4 do emu.frameadvance() end
        local nx, ny, nz = pos()
        local nr = room() ~= r0 and room() or nil
        local d = math.abs(nx - node.x) + math.abs(ny - node.y) + math.abs(nz - node.z)
        local battle = in_battle()
        if not battle and not nr and d < 3 then
          -- frozen or wall? if Mario also ignores the opposite input, look for a battle transition
          local st2 = memorysavestate.savecorestate()
          for f = 1, 6 do joypad.set(pad("R")); emu.frameadvance() end
          local ax = pos()
          if math.abs(ax - nx) < 2 then battle = froze_into_battle(150) end
          memorysavestate.loadcorestate(st2); memorysavestate.removestate(st2)
        end
        learn(r0, node.cell, mk, nx - node.x, ny - node.y, nz - node.z, battle, nr, node.hh - h(nx, ny, nz))
        tried[#tried+1] = mk
        if d >= 3 or nr then moved_any = true end
        if battle then
          if opts.want_battle and opts.want_battle() then found = done_path(node, m); tag = "battle"; break end
        elseif goal and goal() then found = done_path(node, m); tag = "goal"; break
        elseif nr then
          if nr == dest or opts.any_room then found = done_path(node, m); tag = "room"; break end
        elseif d >= 3 then
          local ck = cellkey(nx, ny, nz)
          if not seen[ck] then
            seen[ck] = true
            local nh = h(nx, ny, nz); if nh < best then best = nh end
            open[#open+1] = {st = memorysavestate.savecorestate(), path = done_path(node, m), g = node.g + m[2], hh = nh, cell = ck, x = nx, y = ny, z = nz}
          end
        end
      end
    end
    if not found and not moved_any and #tried >= 4 then
      -- every move failed from here: Mario is frozen. Cutscene/dialog (event) unless it was a battle.
      local T = NAV.trans[R] and NAV.trans[R][node.cell]
      if T then for _, mk in ipairs(tried) do if T[mk] and T[mk].blocked then T[mk] = nil end end end
      memorysavestate.loadcorestate(node.st)
      if not froze_into_battle(150) and #node.path > 0 and opts.event_ok ~= false then found = done_path(node); tag = "event" end
    end
    memorysavestate.removestate(node.st); exp = exp + 1
    check_abort(); if exp % 4 == 0 then heartbeat() end
    if #open > 160 then
      table.sort(open, function(a, b) return a.g * GW + a.hh < b.g * GW + b.hh end)
      for i = #open, 161, -1 do memorysavestate.removestate(open[i].st); open[i] = nil end
    end
    if exp % 30 == 0 then check_abort(); nav_save(); heartbeat()
      if opts.routefile then local p = read_route(opts.routefile); if p then found = p; tag = "peer"; break end end
    end
  end
  for _, n in ipairs(open) do memorysavestate.removestate(n.st) end
  if client.invisibleemulation then client.invisibleemulation(false) end
  nav_save()
  if found and opts.routefile and not read_route(opts.routefile) then write_route(opts.routefile, found, tag) end
  return found, tag, exp, best
end
function write_route(file, path, tag) local t = {} for _, m in ipairs(path) do t[#t+1] = m[1] .. ":" .. m[2] end
  local f = io.open(ROOT .. "routes\\" .. file, "w"); f:write((tag or "?") .. "|" .. table.concat(t, ",")); f:close() end
function read_route(file)
  local f = io.open(ROOT .. "routes\\" .. file, "r"); if not f then return nil end
  local s = f:read("a"); f:close(); if not s or s == "" then return nil end
  local tag, body = s:match("^([^|]*)|(.*)$"); body = body or s
  local p = {} for mv, n in body:gmatch("(%a+):(%d+)") do p[#p+1] = {mv, tonumber(n)} end
  return #p > 0 and p or nil, tag
end
function run_moves(path) for _, m in ipairs(path) do fa(m[2], m[1]); fa(4) end end

------------------------------------------------------------------ room graph
function link_px(l) local x, y, z = tile2px(l.x, l.y, l.z) return x, y, z end
-- BFS over exit/event links (world-map links excluded). Returns list of links to follow.
function room_path(from, to, avoid)
  if from == to then return {} end
  local prev, q, qi = {[from] = false}, {from}, 1
  while qi <= #q do
    local r = q[qi]; qi = qi + 1
    local rr = WORLD.rooms[r]
    for _, l in ipairs(rr and rr.links or {}) do
      if l.k ~= "map" and prev[l.to] == nil and not (avoid and avoid[l.to]) then
        prev[l.to] = {r, l}; q[#q+1] = l.to
        if l.to == to then
          local path, cur = {}, to
          while prev[cur] do table.insert(path, 1, prev[cur][2]); cur = prev[cur][1] end
          return path
        end
      end
    end
  end
  return nil
end

------------------------------------------------------------------ cheap direct walk (from the Croco lab's goto_px), tried before any search
-- returns "goal" | "room" | "battle" | "event" | "fail"
function walk_to(tx, ty, tz, goal, maxsteps)
  local r0 = room(); local best, since, esc = 1e9, 0, 0
  for step = 1, (maxsteps or 120) do
    if room() ~= r0 then return "room" end
    if in_battle() then return "battle" end
    if goal and goal() then return "goal" end
    local x, y, z = pos()
    local dx, dy = tx - x, ty - y
    local dist = math.abs(dx) + math.abs(dy)
    if dist < best - 1 then best = dist; since = 0 else since = since + 1 end
    if since > 25 then return "fail" end
    local h = dx > 0 and "R" or "L"; local v = dy > 0 and "D" or "U"
    local d
    if math.abs(dx) < 4 then d = v elseif math.abs(dy) < 3 then d = h
    elseif math.abs(dx) > 2 * math.abs(dy) then d = h elseif math.abs(dy) > 2 * math.abs(dx) then d = v else d = v .. h end
    fa(6, d)
    local x2, y2, z2 = pos()
    if math.abs(x2 - x) + math.abs(y2 - y) + math.abs(z2 - z) < 2 then
      if froze_into_battle(4) then return "battle" end
      esc = esc + 1
      local k = esc % 5
      if k == 1 then fa(24, d .. "B") elseif k == 2 then fa(14, h) elseif k == 3 then fa(14, v)
      elseif k == 4 then fa(10, (h == "R" and "L" or "R")); fa(12, v .. "B") else fa(10, (v == "D" and "U" or "D")); fa(12, h .. "B") end
      if esc > 12 then
        -- maybe frozen by a cutscene rather than walls
        local x3, y3 = pos(); fa(8, "R"); local x4 = pos(); if math.abs(x4 - x3) < 2 then fa(8, "L"); local x5 = pos(); if math.abs(x5 - x3) < 2 then return "event" end end
        return "fail"
      end
    end
  end
  return "fail"
end
