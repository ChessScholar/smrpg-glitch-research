# Swap without Bowser, saved at Mario's Pad so the camera fixes itself (JP 1.0, Dec 25 2026)

Same two saves, same trade and same 0.32 ms window as `corner-routine-015-alone`, but no corner routine. Both saves are carried to the save block at Mario's Pad (room 16).

## Why the camera takes care of itself
- The game keeps Mario inside a box on the screen: camera x is Mario's x minus 112 to 144, camera y is Mario's y minus 109 to 125. Some rooms also have limits the camera can't pass (level header 1D0040 + 18 x room, byte 2 bit 7 = limits on).
- Mario's Pad has a left limit of 48. Once Mario has been to the left of the block, camera x is 48 and stays there until he passes x 192.
- The jump pulls camera y down to a fixed value. After loading, Mario always stands at (160,285). Loading + a well timed jump (height 45 to 4E hex) saves exactly 164, for every first save between 164 and 182 (8 values x both files x 9 good press frames, padraw.py). A badly timed jump (height 51 or more) saves 163 or less, and camera y never goes back up by loading and jumping.
- So do NOT make an extra "camera save" first: one mistimed jump there would spoil that slot for good without a sign. Keep the walked-up saves in slots 2, 3 and 4. The timed jump of the try sets height and camera together, so the camera is right whenever the height is right.
- The first jump must start from y 287 or lower on the screen (a gap below the block, not touching it), so the walked-up save has camera y 164 or more.
- Of the 42 rooms with a save block none pins both directions. One direction is pinned in Mario's Pad, Midas River, Tadpole Pond 2 (x), Bandit's Way 1 (y).
- Moleville inn has no limits. Load, walk Left, come back, save, load, jump: the same camera in about half of the files (13 of 29), so about 1 pair in 5.

## Tests
- Snes9x: 71 sloppy walks with both files, then load + well timed jump. Camera y was 164 in all of them. Camera x was 48 in all 28 walks that first went left of the block.
- Checksum: all 277 O x N pairs with equal height and camera pass at 125 cuts, 3C7-443. Travelling adds no other difference.
- BizHawk, real resets with matched heights: passes at 29.28, 29.42, 29.55 ms after the game reads A, fails at 29.20 and 29.62.
- Whole route from power-on, buttons and Resets only, Resets aimed by the script at 29.0-29.8 ms, jump timing random (2 frames spread):
  - Final steps, no extra camera save (padq.lua, runq.sh, runs_31_32_33.txt): 3 of 3 hit, on tries 5, 5 and 17. Swap line and swap screen opened with Mario, Mallow, Geno each time.
  - Older steps with an extra camera save (pad.lua, runp.sh, runs_21_22_23_with_extra_save.txt): 3 of 3 hit (tries 1, 6, 3). Don't use, see above.
- Two of the three hits came with unequal heights (49/45 at 29.31 ms, 46/45 at 29.24 ms), just outside the calculated 14-cut window for unequal heights (29.26-29.30). Another 49/45 at 29.30 failed. The start of the copy seems to shift by a few instructions from try to try (not measured).

## Steps
1. Slot 2 (new save): load, leave the inn and Moleville, map: Right, A, Right, Right, Up, Right, Up, Up, A, Up, Left, A. Hold Up about 1.5 s, hold Left until the trees stop Mario left of the block. Come back in front with a gap, jump, save on slot 2, Reset.
2. Slot 1 (old save): the same, but save on slot 3. Slot 4 as a spare is optional.
3. Each try: load slot 3, hold Up, timed jump, save on slot 1, Reset. Load slot 2, same jump, slot 1, A, Up to Yes, A, Reset 29.26-29.58 ms after the game reads A.

## Odds per try (calculated, one timed press with 2 frames spread, gap spread 5 / 10 / 20 ms)
| Version | 1 in |
|---|---|
| Mario's Pad, or the inn corner done right | 126 / 192 / 354 |
| Inn, short walk only (camera equal 1 time in 5) | 291 / 442 / 815 |
| Inn, camera a few pixels off, height equal (18 cuts, 0.05 ms) or not (14 cuts) | 460 / 700 / 1290 |
| Fixed trade for one known camera difference (92 cuts, 0.24 ms, not tested) | 202 / 308 / 567 |

Each pixel of difference changes the sum by 64 and ChessScholar can't read the difference, so a fixed trade is not practical.

## Idea for a hit that shows on file select (IDEA, not tested)
The world map writes the place name when Mario enters a spot (byte 4CF = the spot's number). Tadpole Pond's rooms never write it themselves. If a trip down Midas River drops Mario at Tadpole Pond without the map, one save could say Midas River and the other Tadpole Pond at the same block (room 74, camera x pinned there too). Then hit and too late would look different. The ride pays coins, so the trade would need new numbers.

## In short (as written for the log)
- REAL (JP 1.0, emulator, 3 of 3 from power-on, buttons and Resets only, Reset aimed by a script; HUMAN by calculation, about 1 in 190 tries): Swap without Bowser from preset 015 alone, both saves made at Mario's Pad. The camera comes out the same by itself after one load and jump, 125 cuts, Reset 29.26-29.58 ms after A.
  Inputs, card and scripts: `save-reset-2026-12-24\marios-pad-015-alone\` (start_card_sloppy.bin, padq.lua, runq.sh). Needs a disproof check and a console try.
- DEAD (JP 1.0, by room header): a save block in a room where the camera can't move at all. None of the 42 rooms pins both directions.
- DEAD as a shortcut (JP 1.0, tested): only walking Left and back in the Moleville inn. Same camera in 13 of 29 saves.
