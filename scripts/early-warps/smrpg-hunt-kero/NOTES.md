# A Kero Sewers Reset a person can hit (JP 1.0, Dec 26 2026)

## Question
The 58:12.6 TAS saves at the Kero Sewers entrance (03E) over a Mushroom Kingdom inn file (1E5) and Resets between save bytes 3C0 and 3C1. One stopping point, 0.0026 ms, about 1 in 6,000 by hand. Can it be better than 1 in 100?

## That exact trick: no (DEAD, reasoned from the copy code)
- A save is one block move from the front to the back (C3:4C16, read again today). Bytes 3C0 and 3C1 only come from two different files if the last copy that wrote 3C0 stopped exactly before 3C1. More Resets in a row, or slots that are erased in between, do not change that.
- New room with the old position (stopping points 3C2-3CF): 14 at most, 0.036 ms.
- No mix of presets 000-012 has a story bit that neither of its two saves has (all 169 pairs, all cuts 440-4EF). So inside one playthrough a wide stretch only repeats things. It never gets past a place the player has not reached.
- Idea tested on paper: new story in front, old "object present" bits (4F0-69B, copied to 40:2D20) behind, to remove a guard that the story adds. Every F2 "switch on" command for rooms up to Moleville was listed: enemies, shop people, Forest Maze objects, no guard on the main path. Not checked by playing.
- Save layout behind the story flags: 3F0-4EF = $7000-$70FF, 4F0-69B = 40:2D20 on (objects), 69C-6BB = 40:3D80 on (boxes), 6BC-6DB = 40:3DA0 on.

## What does work: the old file already sits in the far room
Old = preset 011 (Moleville inn), new = preset 004 (Kero Sewers entrance). A hit = the Kero Sewers Mario (LV 2) in Moleville with Mallow and Geno and the story after Bowyer.
Needs a finished save at Moleville, so it is not a skip.
- Totals before the room number: 004 = 215,466, 011 = 215,138. Fix with the trash can (ゴミばこ, bottom of the second item page), no shop:
  - Moleville file: throw away one 63 (ハニーシロップ, Honey Syrup), one 69 (ツヨクナール, Energizer) and one 6B (レッドヨッシーエキス, Red Essence).
  - Kero Sewers file: throw away 81 (サイフ, Wallet).
  - Both are 215,592 then.
- Stopping points 0CD-3C0 = 756, 1.94 ms (calculated from the two real saves). Real Resets: Reset Instruction 9350 to 10050 in steps of 50 all load (15 of 15).
- Random hand timing, real Resets from one saved moment (aim 36 ms between A and Reset): spread 5 ms 32 of 302, spread 10 ms 24 of 284 (1 in 12), spread 20 ms 13 of 270 (1 in 21).
- Whole rounds from power-on, no save states, spread 10 ms: 9 of 9 rounds ended in a hit, on tries 23, 54, 15, 1, 13, 4, 25, 2, 17 = 9 in 154 (1 in 17), 29 to 44 s a try. Seeds 101 204 202 303 404 505 606 707 808, output in moleville_rounds/.
- Hit on file select: LV 2, two stars, ドゥカティ (Moleville). Early: LV 3, two stars. Too late: LV 2, no star, キノケロ水路 (Kero Sewers).

## Earlier version: nothing later than the Kero Sewers (ChessScholar's follow-up)
Old = preset 002 (Bandit's Way, before Croco 1) after a shopping trip, saved at the Mushroom Kingdom inn (room 031). New = preset 004 (Kero Sewers entrance), unchanged. A hit = the Kero Sewers Mario (LV 2, 225 coins, bag, Wallet, Rare Frog Coin) at the inn with the story before Croco 1.
- Totals before the room number: 004 = 215,466, 002 = 215,989, so 002 must drop by 523.
- Fix with buttons: the shopkeeper's first talk gives a free 66 (Pick Me Up), -153. Then buy 2 of 60 (Mushroom) and 1 of 54 (Antidote Pin), sell 1 of 66. Coins 215 -> 181. All three slots 215,466 from the real saves (bz3/s2.lua, from power-on, no save states).
- First plan (buy 63, 66, 54) was wrong by 153 because the gift was not counted. Always sum the real save.
- No throw-away-only fix exists for any pair new 002-005 over old 000-002 (up to 7 items from the new file, 3 from the old).
- Stopping points 0CD-3C0 = 756, 1.94 ms (calculated). Real Resets 9350-10050 in steps of 50 all load (15 of 15), 9150-9300 and 10100-11150 empty, 9000-9100 old file, 11200 on new file.
- Random hand timing from one saved moment, aim 36 ms: spread 10 ms 52 of 600 (1 in 12), spread 20 ms 30 of 600 (1 in 20).
- Whole rounds from power-on, no save states, spread 10 ms: 8 of 8 rounds ended in a hit, on tries 8, 14, 22, 4, 4, 38, 3, 3 = 8 in 96 (1 in 12), 35 to 45 s a try with 45 repairs. Every hit loaded at the inn (031) with LV 2 and 225 coins, walked out to 017, saved in slot 4 and loaded again after a Reset. Seeds 111 212 313 414 515 616 717 818, output in early_*.txt.
- Not a skip: 004 only has 004's stats and items in front. Script check: the only item checks before Moleville that were seen are the Wallet (event 395) and Cricket Jam (1111), neither on the main path. Script listing only.
- Repeats (from the story bytes, not played): Croco 1, Mack and the town rewards after 002.

## Files
bz/lib.lua, a6.lua (makes the card with buttons), b1.lua (sweep), c1.lua (odds), r.lua + loop.sh (whole rounds), bz/img/start.bin (presets), bz/img/cardA.bin (slot 1 and 3 Moleville, slot 2 Kero Sewers)

Early version: elib.lua, lookE.lua, sweepE.lua, oddsE.lua, rE.lua + loopE.sh (rounds, output early_*.txt), bz3/s2.lua (shopping trip), bz3/img/early.bin, bz3/img/cardE.bin, guide/EARLY_READY.srm, guide/EARLY_START.srm, guide/KERO_START.srm (untouched 011 + 004), bz3/s1.lua (throw-away steps from power-on).
