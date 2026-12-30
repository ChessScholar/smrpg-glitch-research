-- seq 1796700031
-- jump physics probe in Kero room 301 (ckpt_005, no pokes). Does any input pattern (held B, mid-air B, B on the
-- landing frame = "twirl", moving vs standing) give more than the normal 45 px?
ls("ckpt_005"); fa(5)
local base = memorysavestate.savecorestate()
local function run(tag, seq)
  memorysavestate.loadcorestate(base)
  local _, _, z0 = pos()
  local zmax, trace = 0, {}
  for f = 1, #seq do
    joypad.set(pad(seq[f])); emu.frameadvance()
    local _, _, z = pos(); if z > zmax then zmax = z end
    if f <= 90 then trace[#trace + 1] = z - z0 end
  end
  out(tag, "peak", zmax - z0, "trace", table.concat(trace, ",", 1, math.min(#trace, 90)))
end
local function rep(s, n) local t = {} for i = 1, n do t[#t + 1] = s end return t end
local function cat(...) local t = {} for _, a in ipairs({...}) do for _, v in ipairs(a) do t[#t + 1] = v end end return t end
run("tap B", cat(rep("B", 2), rep("", 60)))
run("hold B", cat(rep("B", 60)))
for k = 3, 30, 3 do run("B then B@" .. k, cat(rep("B", 2), rep("", k - 2), rep("B", 2), rep("", 60))) end
-- jump again exactly around landing (normal jump lasts ~27-28 frames)
for k = 24, 32 do run("rejump@" .. k, cat(rep("B", 2), rep("", k - 2), rep("B", 2), rep("", 60))) end
-- moving jumps
run("moving U tap B", cat(rep("U", 6), rep("UB", 2), rep("U", 60)))
run("moving U hold B", cat(rep("U", 6), rep("UB", 40), rep("U", 20)))
run("moving U rejump@28", cat(rep("U", 6), rep("UB", 2), rep("U", 26), rep("UB", 2), rep("U", 60)))
-- Y / X / A / L / R during a jump
for _, b in ipairs({"Y", "X", "A", "L", "R", "S"}) do run("B then " .. b .. "@8", cat(rep("B", 2), rep("", 6), rep(b, 2), rep("", 60))) end
