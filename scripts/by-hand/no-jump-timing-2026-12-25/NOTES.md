# Swap without Bowser with no timed jump and no exact spot (JP 1.0, Dec 25 2026)
Question: a setup that needs no Mario jump or movement setup. Steps: NEW_GAME_ROUTE_NO_TIMED_JUMP.md.

## What in the save comes from Mario and the block
Cuts 3C7-443 all work only if N and O agree on every byte before the cut.
- Mario's position (x, y, facing): always the same after hitting a block, the save event puts Mario on the block's spot. Costs nothing.
- 3D4, block height at the hit (45 to BB, 64 frame cycle): must be equal, otherwise 14 cuts (3C7-3D4) are left instead of 125.
- 3D8-3E7, camera: must be equal. At Mario's Pad x becomes 48 once Mario has been left of the block, y becomes 164 after a load and a jump if the first save had 164 or more, which means the first jump started from a gap (y 287 or more).
- 40A ($701A) differs in walked-up saves and is equal after a load.

## Mashing B after a load (Mario's Pad)
- Presses before frame 224 after picking the file are ignored (j2.py), so the first press that counts falls in the first 6 to 9 frames: heights 49 47 46 45 45 45 46 47 49. Same table for first saves at heights 45, 59, 80, A0; BB lands 1 frame later.
- 18 O and 18 N saves with random mashing (j6.py): camera equal in all, height equal in 92 of 324 pairs (0.28), those pass at 125 cuts, the rest at 14.
- Up must be held. Without it Mario never hits the block (0 of 42).
- B can go on for 110 frames after the hit before it closes the save menu.
- Odds, using the measured rates of the corner routine (1 in 99 with equal height, 1 in 690 without): 1 in 256. Timed jump with the same sum: 1 in 207.

## First saves at Mario's Pad (j4, j5, j7)
- Left of the block (x 152 or less) and a jump from a gap: camera right in 81 of 82 saves. The miss came from mashing instead of one jump.
- Straight to the block without passing its left side: camera x 48 to 61, wrong in 14 of 24. Touching the block from below: often 161 to 163.
- The failure can't be seen on the screen.

## Whole route
3 of 3 rounds (BizHawk): both first saves made again each round with random sloppy walking from the Moleville state of ChessScholar's movie (Bowser, trade, second save included), then power-on, mashing with a random period of 5.5 to 9 frames, Resets aimed by the script at 29.0-29.8 ms. Hits on tries 5, 9 and 10. Swap line and swap screen with 3 members each time. ez_1.log to ez_3.log.

## Other ideas checked
- Save menus without a block: event 2078 (Monstro Town, after Bowser), 3090 (debug room, no route), 2561 (no home found). None before Bowser joins.
- X menu first, then mash B (j3.py): the block is then on the steep part of its cycle (59 to 8C), matches less often.
- Leaving the save menu and hitting the block again (j1.py): same problem, no fixed height.
- Melody Bay (Tadpole Pond, room 74), reachable from Moleville by Right, A, Right, Right, Up, A. Camera x is always 480 there. Holding Right below the block always ends at (681,253) and Up + B hit the block from there in 30 of 30. But the first saves from that spot had the usual camera (139.5) in only 29 of 34, and after a load the first presses give 45 46 47 49 4B 4E 51, all different, so equal heights only about 1 time in 6 or 7: about 1 in 360 per try (calculated). Worse than Mario's Pad. Not played to a hit.
