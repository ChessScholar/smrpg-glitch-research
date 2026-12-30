# Swap without Bowser from preset 015 alone, with a 0.32 ms Reset window (JP 1.0, Dec 25 2026)

Party Mario, Mallow, Geno + Swap. Builds on "Disprove Super Star party swap" (swap-from-015-alone: N = 823/829 coins, O = after Bowser joins, 69 coins less through the Finger Shot + Maple Syrup / Work Pants trade).
That version worked for 14 cuts (3C7-3D4) because byte 3D4 (height at the jump) and 3D8-3E7 (camera) differed. This one makes both repeat, so all 125 cuts 3C7-443 work.

## What was found
- Height 3D4: the block bobs in a 64-frame cycle and is at its top when Mario lands after a load (frame about 236). B pressed 6 to 7 frames later gives 45 hex, 2 frames either side 45 to 49. Next chance 64 frames later. Holding B is not buffered. Up must be held.
- Camera: walk out of the inn and in again, tap Up 6-17 frames, hold Left, Up, Left, Up. Mario stands at (32,104). Jump while the block is low: camera 50FA/88FF in 41 of 41 walks with height 4E or lower. Heights 51-59 sometimes gave 80FF/85FF. After a reload with Up held the camera never moved again.
- Checksum windows over 1,296 pairs of saves: same height + camera 125 cuts, height differs 14 cuts, only camera differs 26 cuts.
- Real resets (BizHawk SubBSNES): 125 instructions in a row, 10081-10205, 29.26-29.58 ms after the game reads A. Height mismatch: 10081-10094.
- Written steps from power-on, buttons and Resets only, random jump timing: 3 of 3 runs reached Swap (tries 5, 1, 4). Resets were aimed at 29.0-29.8 ms by the script, not by a person. Start card had 829/760 coins; ChessScholar's 823/754 differ by the same 69 and give the same sums.
- Random human-like Resets (gap spread 10 ms, jump spread 2 frames): 1 hit in 75 tries.
- Looking at the X menu before the jump changes nothing (43 random timings on each file). So after a "too late", slot 1 holds the new save: jump and try on slot 3 straight away. 2 of 2 hits in BizHawk with matched heights.

## Odds per try (calculated, odds.py, gap spread 5 / 10 / 20 ms)
| Version | 1 in |
|---|---|
| 015 alone, corner + one timed press | 126 / 192 / 354 |
| same, tapping B | 169 / 257 / 473 |
| 015 over 016, no walk, 3 items thrown away, one timed press | 224 / 340 / 627 |
| 015 over 016, tapping B | 270 / 411 / 758 |
| 015 alone without the corner | 511 / 777 / 1433 |
| never-used slot, one Reset | hundreds of thousands |

Two Resets: first step 1 in 50 / 76 / 139, but the second Reset hits before spoiling the first only 0.70 / 0.40 / 0.17 of the time, and the trade between them depends on where the first landed, so the card must be read. The camera doesn't spoil either step, but it changes which trade is needed.

## Seeing the result on file select
Level (byte 0) and name come from the new save, stars (4C5) and place (4CF) from the old one.
- Place can't differ at this inn: both Moleville outdoor rooms (102, 108) write place 18 hex on entry (events 1644, 1649), and the inn is entered from there.
- Stars: a 2-star new save or a 4-star old save changes bytes from 3F6 on, so at most about 47 of the 125 cuts are left (compared with the presets, not tested).
- Saves at two different blocks: at most about 57 to 91 cuts, plus a corner routine and trade of their own (estimate, not tested).
- Level: would mark "too early" only. Booster Pass fights give 6 to 8 EXP each, Mario needs 64. Bytes 3C7-443 that changed in the pass were 3FC, 406, 408, 40A only (the return to the inn was not checked). But save byte C8 went from 3F to 03 at the victory pose in some fights. It is not shown in the game, cause unknown, and it shifts the sum by 60, so every hit would be lost without a sign. EXP was edited in these tests.
- Hit and too late can only differ by stars or place, so they always look the same with this pair.

## Does the picture move? (Snes9x, picture compare)
- Loading a corner save with Up held and jumping: no scroll at all from mid-fall to the block hit, 2 press times on each of the two files.
- Jump from the corner in the re-save: the picture slips about 3 pixels, also with a good press. The saved camera is still 50FA/88FF. Presses 16 to 34 frames after the block starts down gave 80FF or 6FFF instead.
- Files with the same camera show the room in the same place after loading, so loading all four slots is a check ChessScholar can do by eye.
