-- seq 1796700024
-- Mario's Pad intro timing, take 2 (nav walk_to for movement). (A) usual: Toad -> try to leave -> save-box tutorial ->
-- leave. (B) Toad -> jump onto the save block (event 80 sets $7052.7) -> back out of the save menu with B -> leave.
-- Frames from the first controllable frame outside the house to the first world-map frame (WRAM $09E5 = 8). No RAM pokes.
local function onmap() return memory.read_u8(0x09E5, "WRAM") == 8 end
local function obj(k) for _, o in ipairs(objects()) do if o.k == k then return o.x, o.y, o.z end end end
local function dir_to(tx, ty)
  local x, y = pos(); local dx, dy = tx - x, ty - y
  local h = dx > 0 and "R" or "L"; local v = dy > 0 and "D" or "U"
  if math.abs(dx) < 3 and math.abs(dy) < 3 then return "" end
  return (math.abs(dx) < 3) and v or ((math.abs(dy) < 2) and h or v .. h)
end
local function talk_toad()
  for tries = 1, 60 do
    if flag("7053.0") == 1 then return true end
    local tx, ty = obj(8); local x, y = pos()
    if math.abs(tx - x) + math.abs(ty - y) > 22 then fa(3, dir_to(tx, ty))
    else fa(1, dir_to(tx, ty)); press("A", 2, 4); for i = 1, 80 do if flag("7053.0") == 1 then break end; press("A", 2, 10) end end
  end
  return flag("7053.0") == 1
end
local function wait_control() for i = 1, 400 do if controllable() then return true end; press("A", 2, 6) end return false end
local function wait_map(n) for i = 1, n do if onmap() then return true end; fa(1) end return onmap() end

ls("e18_outside"); fa(1)
local x0, y0 = pos(); local bx, by, bz = obj(7)
out("start", x0, y0, "room", room(), "block k7", bx, by, bz, "toad k8", obj(8))

-- A) usual
local F0 = emu.framecount()
local ok = talk_toad(); wait_control()
local F1 = emu.framecount()
local w1 = walk_to(336, 410, 0, function() return flag("7052.7") == 1 or onmap() end, 300)
wait_control()
local F2 = emu.framecount()
local w2 = walk_to(336, 410, 0, onmap, 300)
local m = wait_map(400)
local F3 = emu.framecount()
out("A usual: toad", ok, "talk", F1 - F0, "walk+tutorial", F2 - F1, w1, "walk to map", F3 - F2, w2, "TOTAL", F3 - F0, "onmap", m, "7052.7", flag("7052.7"))
client.screenshot(BASE .. "shots\\e19_A_map.png")

-- B) save block
ls("e18_outside"); fa(1)
F0 = emu.framecount()
ok = talk_toad(); wait_control()
local T = memorysavestate.savecorestate()
local hit = nil
for _, c in ipairs({{28, 0, "L"}, {-28, 0, "R"}, {0, 14, "U"}, {0, -14, "D"}, {20, 10, "UL"}, {-20, 10, "UR"}, {20, -10, "DL"}, {-20, -10, "DR"}}) do
  memorysavestate.loadcorestate(T)
  walk_to(bx + c[1], by + c[2], 0, nil, 120)
  fa(2, c[3] .. "B"); for i = 1, 50 do fa(1, c[3]); if flag("7052.7") == 1 then break end end
  if flag("7052.7") == 1 then hit = c; break end
end
memorysavestate.loadcorestate(T); memorysavestate.removestate(T)
F1 = emu.framecount()
if hit then
  walk_to(bx + hit[1], by + hit[2], 0, nil, 120)
  fa(2, hit[3] .. "B"); for i = 1, 50 do fa(1, hit[3]); if flag("7052.7") == 1 then break end end
end
local F2 = emu.framecount()
client.screenshot(BASE .. "shots\\e19_B_menu.png")
local back = false
for i = 1, 80 do if controllable() then back = true; break end; press("B", 2, 12) end
local F3 = emu.framecount()
local w3 = walk_to(336, 410, 0, onmap, 300)
m = wait_map(400)
local F4 = emu.framecount()
out("B savebox: toad", ok, "talk", F1 - F0, "to block+hit", F2 - F1, hit and (hit[1] .. "," .. hit[2] .. hit[3]) or "nohit", "menu", F3 - F2, "walk to map", F4 - F3, w3, "TOTAL", F4 - F0, "onmap", m, "back", back, "7052.7", flag("7052.7"))
client.screenshot(BASE .. "shots\\e19_B_map.png")
