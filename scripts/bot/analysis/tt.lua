-- tt.lua : run the static targets from analysis\tt_targets.lua on the bot cluster.
-- Needs core.lua (+ nav.lua for walk_to, run.lua for go_room on main, gx.lua for gx_run on workers).
dofile(ROOT .. "analysis\\oracle.lua")
TT = dofile(ROOT .. "analysis\\tt_targets.lua")
for _, t in ipairs(TT) do
  local s = {}
  for _, c in ipairs(t.behind) do s[c] = true end
  t.bset = s
end

function tt_get(id) for _, t in ipairs(TT) do if t.id == id then return t end end end

-- nil while Mario is on the legal side; otherwise a short reason string
function tt_where(t)
  local r = room()
  if r ~= t.level then
    if t.dest[r] then return string.format("entered room %03X", r) end
    return nil
  end
  local x, y, z = pos()
  local idx, cx, cy, d = oracle_cell(x, y)
  if idx and t.bset[idx] and d < 0.9 then return string.format("behind cell (%d,%d) z%d", cx, cy, z) end
  local why, info = oracle_check(x, y, z, r)
  if why == "wall" or why == "below_floor" then return oracle_str(why, info) end
  return nil
end

function tt_roi(t, sx, sy, pad)
  pad = pad or 200
  return {x0 = math.min(sx, t.target.x, t.base.x) - pad, x1 = math.max(sx, t.target.x, t.base.x) + pad,
          y0 = math.min(sy, t.target.y, t.base.y) - pad, y1 = math.max(sy, t.target.y, t.base.y) + pad}
end

local function prog(line) appendf(ROOT .. "logs\\tt_progress.txt", os.date("%H:%M:%S ") .. line) end

-- main only: build states\tt_<id>.State in the target level and try a plain walk past the barrier
function tt_prepare(t)
  ls(t.ck); settle(80, "tt")
  if room() ~= t.level then go_room(t.level, 4) end
  if room() ~= t.level then local s = string.format("%s NOT REACHED from %s (room %03X)", t.id, t.ck, room()); prog(s); return s end
  settle(150, "tt")
  ss("tt_" .. t.id)
  local x, y, z = pos()
  local pre = tt_where(t)
  local st = memorysavestate.savecorestate()
  local w = walk_to(t.base.x, t.base.y, t.base.z, function() return tt_where(t) ~= nil end, 250)
  local wh = tt_where(t)
  local bx, by, bz = pos()
  local br = room()
  memorysavestate.loadcorestate(st); memorysavestate.removestate(st)
  local s = string.format("%s ready L%03X start %d,%d,%d | at start=%s | plain walk=%s -> %s (end %d,%d,%d room %03X)",
    t.id, t.level, x, y, z, tostring(pre), w, tostring(wh), bx, by, bz, br)
  prog(s)
  return s
end

-- test 1: do $7043-$7046 / selector variables survive a normal room change?
function scratch_test(ck, dest)
  ls(ck); settle(80, "s1")
  local r0 = room()
  local probes = {{0x7043, 0xA5}, {0x7044, 0x5A}, {0x7045, 0xC3}, {0x7046, 0x3C}, {0x7026, 0x77}, {0x7027, 0x00},
                  {0x70AC, 0x09}, {0x70AD, 0x0B}, {0x70C0, 0x0D}}
  for _, p in ipairs(probes) do memory.write_u8(p[1] - 0x7000 + 0x3000, p[2], "SA1 BWRAM") end
  local before = flags_snap()
  local ok = go_room(dest, 3)
  settle(150, "s1")
  local res, kept = {}, 0
  for _, p in ipairs(probes) do
    local v = evbyte(p[1])
    if v == p[2] then kept = kept + 1 end
    res[#res+1] = string.format("$%04X %02X->%02X%s", p[1], p[2], v, v == p[2] and "" or "!")
  end
  local s = string.format("SCRATCH %s %03X->%03X reached=%s now=%03X kept %d/%d | %s | all $7000-$71FF diffs: %s",
    ck, r0, dest, tostring(ok), room(), kept, #probes, table.concat(res, " "), table.concat(flags_diff(before, flags_snap()), " "))
  prog(s)
  return s
end

-- worker job: Go-Explore around one target; hits go to logs\gx_hits_tt_<id>.txt and states\gx_hit_tt_<id>_*.State
function tt_search(id, seconds, seed, o)
  o = o or {}
  local t = tt_get(id)
  ls("tt_" .. id)
  local x, y, z = pos()
  local zt = (t.kind == "trigger" or t.kind == "wall") and 48 or 8
  return gx_run({tag = "tt_" .. id, seconds = seconds or 600, seed = seed or 1, starts = {"tt_" .. id}, pjump = o.pjump or 0.45, maxlen = o.maxlen or 20,
    roi = tt_roi(t, x, y, 220), target = {x = t.target.x, y = t.target.y, z = zt}, reach = 64,
    goal = function() return tt_where(t) ~= nil end, why = function() return tt_where(t) or "" end})
end
