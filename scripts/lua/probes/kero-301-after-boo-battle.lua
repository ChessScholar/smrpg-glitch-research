-- seq 1796700039
-- vanilla. After the mid-air Boo battle (state e31_postbattle = first frame after the battle), Mario is put back
-- at (224,813,199), then at ~frame 62 moved to object k1's spot (288,829,411), hovers until ~frame 140 and falls onto the
-- save block. 1: can he be steered during the hover / fall (onto the pillar 224, or into the pipe 240 -> room 401)?
-- 2: what are objects k1..k6 (raw), and where is k1 after a normal room entry (301 -> 57 -> 301)?
local LOGF = BASE .. "e32_log.txt"
local function log(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end local s = table.concat(t, " "); out(s); appendf(LOGF, s) end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 60 do fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 3 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z end
  return pos()
end
local function objraw(k) local b = memory.read_bytes_as_array(0x2000 + 0x60 * k, 0x20, "SA1 BWRAM") local t = {} for i = 1, #b do t[i] = string.format("%02X", b[i]) end return table.concat(t, "") end

-- 1: steering during the hover/fall
ls("e31_postbattle")
local S0 = memorysavestate.savecorestate()
local hit = nil
for _, ts in ipairs({1, 40, 62, 100, 139}) do
  for _, d in ipairs({"U", "UL", "L", "UR", "R", "D", "DL", "DR"}) do
    for _, dur in ipairs({10, 20, 30, 45, 200}) do
      memorysavestate.loadcorestate(S0)
      local r0 = room()
      local t, lx, ly, lz, moved = {}, nil, nil, nil, false
      for f = 1, 260 do
        fa(1, (f >= ts and f < ts + dur) and d or "")
        if room() ~= r0 then break end
        local x, y, z = pos()
        if x ~= lx or y ~= ly or z ~= lz then if #t < 60 then t[#t + 1] = string.format("%d:%d,%d,%d", f, x, y, z) end; lx, ly, lz = x, y, z end
      end
      local x, y, z = pos()
      local tag = string.format("1 start %d dir %s dur %d -> room %d pos %d,%d,%d", ts, d, dur, room(), x, y, z)
      if room() ~= r0 or (z >= 220 and z < 300) then
        log(tag, "| ", table.concat(t, " "))
        if room() ~= r0 and not hit then hit = tag; for i = 1, 400 do if controllable() then break end; fa(2) end; ss("e32_r" .. room()); client.screenshot(BASE .. "shots\\e32_r" .. room() .. ".png"); log("1 now in room", room(), "pos", pos()) end
        if room() == r0 and not hit then ss("e32_highrest") end
      elseif d == "U" and dur == 200 then
        log(tag, "| ", table.concat(t, " "))
      end
    end
  end
end
log("1 result:", hit or "no room change")

-- 2: objects k1..k6
ls("ckpt_005"); fa(2)
for k = 1, 6 do log("2 ckpt k" .. k, objraw(k)) end
log("2 mario k0", objraw(0))
