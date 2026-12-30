# Disproof check: Factory skip with no post-Bowser save (JP 1.0, Dec 25 2026)

**Verdict: held.** 3 of 3 whole runs from power-on in BizHawk (SubBSNESv115+), and a control without the swaps can't get there. REAL, TOOL-ONLY. US not tested, expected similar.

## What was run
Each run started on a freshly started emulator with `card_start_015_009.bin` (slot 1 = preset 015, slot 2 = preset 009, slot 3 = 015 again, not used). Buttons and one reset only, no save states, no memory writes. The walking is steered by a script that reads Mario's position.

| Run | Reset at instruction | Hold / gap frames | Extra idle | End |
|---|---|---|---|---|
| j1 | 10114 | 2 / 8 | 0 | room 15E, Smithy's Factory |
| j2 | 10118 | 3 / 9 | 17 | room 15E, Smithy's Factory |
| j3 | 10122 | 4 / 11 | 43 | room 15E, Smithy's Factory |
| control, no swaps | 10118 | 3 / 9 | 17 | map stop 3, room 00F |

Control, all map stops reachable from there (searched with save states): 21 stops, not 4 (Keep) and not 5 (Factory).

## Inputs
1. Load 015 (slot 1), wait 39, hop on the inn save block, save over slot 1 (3D4 = 140).
2. Power off and on. Load 009 (slot 2), wait 69, hop, save over slot 1, reset at instruction 10114-10122 (3D4 = 122). Slot 1 is then byte for byte the claim's `JP_real_reset_009_over_015.srm` in all three runs.
3. Load slot 1 without moving the cursor. Left moves it to slot 2, which is plain 009.
4. Out of the Rose Town inn to the map. Down, Left, Left, A, Left, A: Booster Pass. Area 1, area 2 (around the enemy holes, no fight in any run), map, Left, A: Booster Tower.
5. Talk at the door, walk back, Bowser joins third (party Mario, Mallow, Bowser). Say no to the swap tutorial.
6. Map Right, Right, A: Moleville, inn. X, Down x6, A. Right, Down x224, Left, A, Right, Up x55, A, Down x58, Left, A, Right, Up x52, A, B.
7. Out to the map, Right, A, Right: Rose Town, in and out. Map R U R R R A U L U A U: Keep, in and out. Up, A: Factory.

## Window
10114 to 10122 all work, 10104-10113 and 10123-10132 all fail. 9 instructions, about 22 microseconds.

## Can 009 and 015 come from one playthrough?
Yes, nothing found against it. Compared the presets 009 to 015 step by step:
- EXP, max FP and opened boxes never go down. No box is refilled.
- No lasting story flag is lost. The only bits lost are scratch ones that scripts clear ($7042.0, $7044.6, $7046.1) and working variables from $70A0 up.
- 9 objects are gone in 009 and back in 015. All 9 are in Forest Maze and are put there by its own scripts (events 2427, 2495, 2566, 2611, 2659).

A player needs 009 kept in one slot and 015 saved later in another.

**The catch:** the pair has to match. Bytes 0-3E7 of both saves must add up to the same number, and byte 3D4 (save block bob) can only make up a limited difference. Without 3D4, 009 and 015 are 19 apart. Of the 45 pairs of presets 002-010 over 011-015, only 4 are within 150 of each other: 009/015 (19), 010/012 (10), 008/012 (70), 006/012 (104). So another playthrough would have to tune coins or items first. That tuning was not tried.

## Not checked
US, a console, saving after the skip with this party, playing the Factory to the end, other save pairs.

## In short (as written for the log)
- REAL, TOOL-ONLY, JP 1.0: Factory skip without a post-Bowser save. 009 (wait 69) saved over 015 (wait 39), reset at instruction 10114-10122, Bowser joins third at Booster Tower, two swaps in the Moleville inn, Rose Town, Keep, Factory. Disproof held, 3 of 3 from power-on in BizHawk, control reaches neither Keep nor Factory.
- 009 and 015 fit one playthrough (EXP, boxes, story flags, objects). The two saves must add up to the same sum, so other playthroughs need coin or item tuning (not tried). Notes: `glitch-research\no-bowser-swap-2026-12-25\disproof-check\`.

## Files
`ns_*.txt` run logs, `card_after_reset_j1.bin` the card right after the reset, `shots\`, `scripts\` (`kn.sh` runs one chain, `ns.lua` has the route). The scripts need the private emulator folder `smrpg-hunt-flowercheck`.
