# Swap screen warps to the ending. Dec 25 2026. JP 1.0, headless Snes9x. US not tested, expected similar
Answer: yes, a buttons-only target closer to the ending exists. Three swaps and two visits to Kero Sewers start the ending from Moleville. No Factory, no Smithy.
Person's guide with pictures: `JP_SWAP_ROUTES_GUIDE.html` in the project folder.

## How sure
- Start: the rebuilt 015 over 016 card (Mario 5, Mallow 5, Geno 7, Moleville inn). Not from a real reset yet, so not REAL yet. TOOL-ONLY for now (reset, and one 1-frame press).
- Plain button lists, no save states, three rhythms: 3 of 3 (rooms 1F9, 1B9, 1FA, THE END). About 4.3 to 4.9 minutes to the start of the ending. Lists: `credits_inputs_JP_a/b/c.txt`.
- Junk 00 and 55 in all 4419 battery RAM bytes the game does not set itself: 2 of 2.
- Controls: last A left out, nothing happens. No table swaps, same last swap: room 000, no ending.
- Mario, Mallow, Bowser and Mario, Bowser, Geno (party list edited, FORCED): same result, 1 of 1 each.
- Prepared word saved at Moleville, power off with junk 55, reload, last swap: ending.

## Inputs (JP)
1. Moleville Mines first room (114): swap spot 210 with 171. Right, Down x209, Left, A, Right, Up x41, A.
2. Visit Kero Sewers entrance (14D), leave.
3. Rose Way first room (04F): swap 211 with 171. Right, Down x210, Left, A, Right, Up x42, A.
4. Visit Kero Sewers entrance again, leave. $7089/$708A is now F9 FF.
5. Tadpole Pond second screen (04A): press X so that $30CE holds 8C when the menu copies it: 14, 50, 78, 114 or 142 frames after first light, then every 64. Swap 155 with 226: Right, Down x154, Left, A, Right, Down x69, A. B, B.

## Why it works
- $3115 (spot 226 of the swap list) means "a room change is waiting". The field checks it when the menu closes (C0:049D, C0:0564, C0:32AA). With bit 7 set it reads a record at $6F69 + 24 x (value and 7F) with no limit: word and 1FF = room, bit 15 = run the room's entrance script.
- 8C points at $7089, inside the story flags. The Kero Sewers entrance script (event 3135) shows many objects, and the swapped room table at 7E:3000 makes those writes land there. First visit gives FF01, second FFF9: room 1F9 with bit 15.
- Room 1F9's entrance script (event 3807) is the ending. Rooms 1B9, 1FA and 10D also run parts of it, 1F0 starts the Smithy fight.

## Misses
- Last X at all 64 moments: 2 ending, 33 nothing, 16 room 155, 9 room 0E0, 2 room 000, 2 room 04B. After a "nothing", going back one screen and repeating works.
- Wrong counts (5 per menu, off by one or by 16): no freeze, no warp.

## Dropped version, and a lead
- A first route used index AF ($73D1). It gave the ending 3 of 3, but that word is never set by the game, so it depends on leftover battery RAM. DEAD as a safe route.
- Lead: with FF FF in that word the last swap loads room 1FF and the room number turns to garbage (2020, 6043, D843), then the game hangs. Memory corruption, cause not studied.

## Factory questions from the order
- Factory scripts read no story flag from the skipped part and no party member that was found. The ending chain starts only from event 3797. Played only as far as Area 02.
- Boss-skip flags seen in the scripts, not tested: 708F.7 Count Down, 708F.6 Gunyolk (may remove the way to Smithy), 7091.3 and 7059.4 Factory Grounds.
- Shorter Factory list, 279 presses: Right, Down x171, Left, A, Right, Down x51, A, Down x5, Left, A, Right, Up x52, A. JP 3 of 3 and US 3 of 3.
- The hand on the swap screen wraps every 16 presses and is off screen on presses 14, 30, 46 and so on. The older note that the cursor is always off screen was wrong.

## Not tested
A real reset start, bsnes or another accurate core, a console, US.

## Log entries
- Not REAL yet, TOOL-ONLY (JP 1.0, 3 of 3 plain button lists from the rebuilt 015 over 016 card, 2 of 2 with junk battery RAM, controls 0): swap screen warps from Tadpole Pond to the ending. Spots 210 and 211 with 171, each followed by a Kero Sewers visit, then 155 with 226 while $30CE = 8C.
  Cause: $3115 picks a room record at $6F69 + 24 x index with no limit. Needs a disproof from the real reset. Notes: glitch-research\credits-warp-2026-12-25.
- FORCED lead (JP 1.0, leftover battery RAM FF FF at $73D1): same last swap with $30CE = AF loads room 1FF, then the room number becomes garbage and the game hangs. Cause not studied.
  Tadpole Pond second screen, state cr8_notable_04A.st. Next: find what writes the room number.
