-- battle.lua : battle policy v0 (requires core.lua)
-- SMRPG battle buttons: A = Attack (then A = confirm target), Y = Special, X = Item, B = Defend.
-- v0 mashes A (attack the default target; A also advances messages and the results screen).
BATTLE_STATS = BATTLE_STATS or {won = 0, frames = 0}
function battle_v0(maxf)
  local f0 = emu.framecount(); local mons = battle_monsters(); local out_of_battle = 0
  LOG("battle start", "monsters", table.concat(mons, ","))
  while emu.framecount() - f0 < (maxf or 9000) do
    if in_battle() then out_of_battle = 0; press("A", 2, 16)
    else out_of_battle = out_of_battle + 1; fa(1); if out_of_battle > 90 then break end end
  end
  local took = emu.framecount() - f0
  BATTLE_STATS.won = BATTLE_STATS.won + 1; BATTLE_STATS.frames = BATTLE_STATS.frames + took
  LOG("battle end", "frames", took)
  return true
end
BATTLE_HANDLER = function() return battle_v0() end
