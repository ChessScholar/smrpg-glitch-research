-- seq 1796700028
-- Go-Explore in Kero Sewers room 301 (ckpt_005, no RAM pokes). Goal: stand at z >= 224 on the pipe pillar, or room 401.
-- The pipe cell (8,100) z15 runs event 3125 = warp to Land's End secret underground. Floor z11 ledge is 48 px below the pillar
-- (jump = 45 px), so look for anything to stand on (opened chest, NPC heads) or odd jump behaviour.
local T_END = os.clock() + 420
local function key(x, y, z) return string.format("%d,%d,%d", x // 6, y // 6, z // 4) end
local archive, keys = {}, {}
local function add(st, x, y, z, path)
  local k = key(x, y, z)
  if archive[k] then memorysavestate.removestate(st); return false end
  archive[k] = {st = st, x = x, y = y, z = z, n = 0, path = path}; keys[#keys + 1] = k; return true
end
local function settle_pos()
  local lx, ly, lz, same = -1, -1, -1, 0
  for f = 1, 40 do
    fa(1); local x, y, z = pos()
    if x == lx and y == ly and z == lz then same = same + 1; if same >= 3 then return x, y, z end else same = 0 end
    lx, ly, lz = x, y, z
  end
  return pos()
end
ls("ckpt_005"); fa(5)
local x0, y0, z0 = pos()
add(memorysavestate.savecorestate(), x0, y0, z0, "")
local DIRS = {"", "U", "D", "L", "R", "UL", "UR", "DL", "DR"}
local best, bestinfo, iters, hit = 0, "", 0, nil
local zcount = {}
while os.clock() < T_END and not hit do
  iters = iters + 1
  -- pick: favour high z and few visits
  local pick, pw = nil, -1
  for t = 1, 12 do
    local k = keys[math.random(#keys)]; local a = archive[k]
    local w = a.z * 2 - a.n * 6 + math.random(40)
    if w > pw then pw = w; pick = a end
  end
  pick.n = pick.n + 1
  memorysavestate.loadcorestate(pick.st)
  local d = DIRS[math.random(#DIRS)]; local len = math.random(1, 18)
  local jump = math.random() < 0.65
  local jat = math.random(0, len)
  local r0 = room()
  local maxz = 0
  for f = 1, len do
    local p = d
    if jump and (f - 1 == jat or f == jat) then p = p .. "B" end
    joypad.set(pad(p)); emu.frameadvance()
    local _, _, z = pos(); if z > maxz then maxz = z end
  end
  if jump then for f = 1, 30 do joypad.set(pad(d)); emu.frameadvance(); local _, _, z = pos(); if z > maxz then maxz = z end; if room() ~= r0 then break end end end
  local x, y, z = settle_pos()
  if room() == 401 then hit = string.format("ROOM 401 via %s %d%s", d, len, jump and "J" or ""); break end
  if room() ~= r0 or in_battle() then goto continue end
  if not controllable() then goto continue end
  zcount[z // 16] = (zcount[z // 16] or 0) + 1
  if z > best then best = z; bestinfo = string.format("(%d,%d,%d) from %s %s%d%s maxz %d", x, y, z, pick.path, d, len, jump and "J" or "", maxz) end
  if z >= 224 then hit = "PLATFORM " .. bestinfo; ss("e23_platform"); break end
  add(memorysavestate.savecorestate(), x, y, z, (pick.path .. " " .. d .. len .. (jump and "J" or "")):sub(-120))
  ::continue::
end
local zc = {} for k, v in pairs(zcount) do zc[#zc + 1] = (k * 16) .. ":" .. v end
table.sort(zc)
out("iters", iters, "cells", #keys, "best resting z", best, bestinfo, "hit", hit or "none", "| resting z histogram", table.concat(zc, " "))
-- list the highest cells
local hi = {} for _, k in ipairs(keys) do local a = archive[k]; if a.z >= 170 then hi[#hi + 1] = string.format("(%d,%d,%d)", a.x, a.y, a.z) end end
out("cells with z>=170:", #hi, table.concat(hi, " ", 1, math.min(#hi, 60)))
for _, k in ipairs(keys) do memorysavestate.removestate(archive[k].st) end
