-- seq 1796700036
-- menu during a jump. Open the X menu at jump frame k, close it, and see what the jump does afterwards
-- (continue / restart / hover). Also try jumping right after the menu closes. Room 301 floor (ckpt_005), no pokes.
ls("ckpt_005"); fa(5)
local base = memorysavestate.savecorestate()
local _, _, Z0 = pos()
local function trace(n, input) local t, mx = {}, 0 for f = 1, n do fa(1, input) local _, _, z = pos() t[#t + 1] = z - Z0 if z - Z0 > mx then mx = z - Z0 end end return t, mx end
for _, k in ipairs({2, 5, 8, 11, 13, 16, 20, 24}) do
  for _, mode in ipairs({"close", "close+B"}) do
    memorysavestate.loadcorestate(base)
    fa(2, "B"); if k > 2 then fa(k - 2) end
    local _, _, zk = pos()
    fa(2, "X"); fa(30)            -- menu open
    local _, _, zm = pos()
    -- close: B until Mario's z changes or 12 presses
    local closes = 0
    for i = 1, 12 do press("B", 2, 6); closes = i; if controllable() then break end end
    local _, _, zc = pos()
    if mode == "close+B" then fa(2, "B") end
    local t, mx = trace(70, "")
    out(string.format("k=%d %s: z at k %d, in menu %d, after close %d (presses %d), peak after %d | %s", k, mode, zk - Z0, zm - Z0, zc - Z0, closes, mx, table.concat(t, ",", 1, 50)))
  end
end
