# What else a cut save can copy (JP 1.0, 2026-12-26)

All byte numbers are hex. "Hit" = a Reset during the save that leaves new bytes in front and old bytes behind, and the file loads.
Tools: headless Snes9x for playing, BizHawk 2.11.1 for real Resets inside a frame. The card was carried between the two. Nobody has done any of this by hand yet.

## In short (as written for the log)

- REAL in emulators (JP 1.0, buttons from preset 001 + real Resets, 3 of 3 Reset moments, one pair of saves; HUMAN by calculation; no fresh disproof yet): second Mallow (マロ) in the Mushroom Kingdom. After-Mallow saved over before-Mallow at the inn (031), stopping points 3C5-471 (173, 0.44 ms). He is crying outside again (event 331 is blocked only by save byte 471 bit 6), his 29 s scene plays, the party is Mario, Mallow, Mallow, and it saves and loads.
  Odds in BizHawk with a 10 ms spread: 48 of 3,000 (1 in 62) when both saves have the same block height. Holding Up and mashing B gave the same height (51) in 37 of 60 tries, so about 1 in 150 if the heights are left to chance (calculated).
- REAL in emulators (JP 1.0, save made earlier with buttons + real Resets, 5 of 5 fights, control 3 of 3): every place in the party is paid EXP on its own. Two Marios getting it twice was already known (the log, "two Marios in the front three", folder smrpg-hunt-twomario); new here is that four Marios get it four times. Party Mario, Mario, Geno, Mallow, Mario, Mario (tower-double-join card 5_end) in Booster Pass: Mario +32 or +36, the others +8 or +9. Normal party: everyone +8 or +9.
- FORCED (JP 1.0, edited party, one fight each): with 6 members the 6th comes back from a load as Mario, so Mario gets double EXP; with 7 he gets triple. Party 0,4,1,3,2 size 6: Mario +2, all others +1.
  Meaning: any member who joined twice, swapped to place 6 and saved, becomes a second Mario for good. Peach is lost instead if she is the one in place 6 at the save.
- FORCED start, then buttons + real Resets 3 of 3 (JP 1.0; HUMAN by calculation): second pair of Lazy Shells (ひまんパタこうら, weapon and armor). Edited: Seed and Fertilizer put in the bag of preset 053 and the file placed in the Rose Town inn (060). Then: give both to the gardener, save (old), open both cloud boxes (room 1A3), save (new). Only save bytes 68, 69 and 47F (bits 0, 1) change, plus 41C. Trade there: sell 1 Able Juice, 1 Fire Bomb, 1 Ice Bomb (611 to 838 coins). Stopping points B1-47F (975, 2.5 ms). 223 of 2,491 human-like tries (1 in 11). Boxes full again, two weapons and two armors after it, saved and loaded.
  Everyone can wear the armor (defense and magic defense +127, attack -50); Mario and Geno wore one each at the same time.
- FORCED: a box opened with a full gear list (30) is used up and the item is lost. Nothing else changes.
- Fact (arithmetic): a pair of saves whose sums fit works in both directions with the same stopping points.
- FORCED, TOOL-ONLY (JP 1.0, Snes9x, party and story of preset 023, plus 003, 017, 018): all 41 rooms that a cut between room bytes 3C0 and 3C1 can give were loaded, also the ones that play a scene. None starts the ending: 1B0 (Johnny at sunset) is an empty beach where Mario can walk. 1C9 (Bowser's Keep, cannonball room) from a Booster Tower save is walkable; its exit was not reached in 2,500 search steps.
- IDEA (calculated): Geno twice. Event 2448 is blocked by save byte 473, at most 144 stopping points (0.37 ms), and the Forest Maze and Bowyer have to be played again.
- IDEA, TOOL-ONLY (calculated): a cut between the bag and the coins (9F to AF, about 16 stopping points, 0.04 ms). New in front after buying = goods kept, coins back. Old in front after selling = coins kept, goods back.
- IDEA, TOOL-ONLY: a cut between the two coin bytes (AF, B0) mixes the numbers, at most 1023 coins. Not found to do anything more: adding coins stops at 999 again.

## Backwards (old save in front, new save behind)
Keeps the old levels, gear, bag and coins with the new room, party and story. It gives back what was spent and takes away what was gained, boss EXP included. In one playthrough that is only a refund. New Game+ (endgame gear and levels over an early story) works by the same sum rule but needs a file from an earlier playthrough. Not tested, reasoned from the save layout.

## Ranking
1. Lazy Shell armor for everyone: 2.5 ms, repeatable, any 100% or all-bosses file. No use in Any% (Seed and Fertilizer are a detour).
2. Second Super Suit at Monstro Town: known, done by hand by ChessScholar.
3. Extra EXP for Mario from a second Bowser (known, 0.85 ms, see smrpg-hunt-twomario) or a second Mallow (new, 0.44 ms): strongest effect, too many tries for a real-time run, good for a TAS.
4. Star box next to the save block in Land's End (107): at least 1.94 ms (calculated), +586 EXP between presets 029 and 030 including paid stars. Not tested.
5. Other gifts near a save: rewards.txt.

## Files
cards/ mallow1.bin and lazy1.bin: slot 1 old, slot 2 new, slot 3 spare. mix*.bin and lz*.bin: cards after a hit (number = Reset instruction). two_*.bin: one save after the second round.
scripts/ copies only. Work folder: smrpg-hunt-dupes
