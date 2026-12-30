# Pairs of saves for Swap: windows, inputs, labels (JP 1.0)

Answers: which old and new saves were tried, how wide the window is, which inputs hit it, how sure it is.
"A over B" = new save A saved over old save B. Numbers like 015 are preset saves (see the word list in the main README). "wait N" = frames before the jump into the save box. "Reset at N" = Reset Instruction number on the 2nd frame after the final A, BizHawk SubBSNES. It fits only those exact inputs. US numbers in brackets where run; US is no longer needed.

## One Reset, old save from after Bowser joined
| Pair | Stopping points | Window | Inputs | Status |
|---|---|---|---|---|
| **015 alone** (Moleville inn, before and after Bowser joins) | 125 (3C7-443) with equal height and camera; 14 (3C7-3D4) without | 0.32 ms; 0.034 ms | Old save: buy 09 and 64, sell 2B (69 coins less, start 768-836 coins). Corner routine: Reset at 10081-10205, 29.26-29.58 ms after A | REAL, TOOL-ONLY so far, 3 of 3. No disproof run |
| Same saves at Mario's Pad | 125 | 0.32 ms | see `../by-hand/steps-015-alone.md` | 3 of 3, no disproof run |
| 015 over 016, Moleville inn | 57 (40B-443) | 0.14 ms | 3D4 must be 92 (decimal) higher in the new file. Card 016/015/016, waits 8 and 27, Reset at 10148-10204 (US 9832-9888 or 9818-9874) | REAL, TOOL-ONLY, held a disproof check, JP and US 3 of 3 |
| 015 over 016, version A (3 items thrown away: 83 and 6B in 016, one 67 in 015) | 58 (3C7-401), 14 without equal heights | 0.15 ms | `../by-hand/dropped-setups.md` | one hit |
| 015 over 016, version B (also the hidden Booster Pass box, room 100, event 2306, in both) | 125 | 0.32 ms | same | one hit |
| 012 over 016 | 48 (3C7-3F6), 14 without | 0.124 ms | 016: buy 2C, sell 61, sell 2B (823, 801, 811, 822 coins). 29.24-29.36 ms | REAL, TOOL-ONLY so far, 3 of 3. No disproof run |
| 008 over 044, Rose Town | 11 (3E8-3F2) | 0.027 ms | wait 6, Reset at 10126 (US 9802) | REAL, TOOL-ONLY, held a disproof check, JP and US |
| 015 over 017 | | 0.121 ms | | calculated, about 1 in 4,200 with chance heights |
| 015 over 018 | | 0.080 ms | | calculated, 1 in 6,400 |
| 014 over 016 or 017 | | 0.05-0.06 ms | | calculated, 1 in 9,000 or worse |
| 015, 012 or 011 over 016, cuts before 3D4 | | 0.023 ms | height doesn't matter | calculated, 1 in 720 |
Older search (`rank.py`, saves as they are): no other preset pair reaches 0.14 ms. **Newer (00:59 Dec 27, `pair-search.md`): with both saves made at the same box, same walk and height, several pairs reach 125 points, for example 012 over 016 with 1 Mid Mushroom thrown away in 016 (calculated).** None beats 0.32 ms.

## One Reset, no save from after Bowser (he then joins as 3rd member)
| Pair | Stopping points | Window | Inputs | Status |
|---|---|---|---|---|
| **009 over 015** | 9 (3E8-3F0) | 0.022 ms | 015 wait 39, power off and on, 009 wait 69, Reset at 10114-10122. No item change | REAL, TOOL-ONLY, held a disproof check for the full route to the Factory, 3 of 3. Skips Geno |
| 009 over 015, both at the Rose Town inn 2F box | 11 (3CA-3D4), any box height (726 of 726) | 0.026 ms | 015 first sells 61 63 66x3 67 69 81 and gear 25 2B (823 to 984 coins). Wait/wait/Reset: 3/11/10077, 17/40/10097, 50/23/10083 | REAL for the Reset step, 3 of 3. Factory walk 1 run in Snes9x |
| 009 over 012 | 20 (41F-432) | 0.050 ms | waits 36 and 2. 11 of 5,120 jump timings | calculated |
| 009 or similar, both saved at the Midas River box | 45 (3C6-3F2) | 0.112 ms | total off by 2,131, trade not worked out | calculated, the widest found of this kind |
| 001 over 015 (Mario alone) | 9 (42D-435) | 0.022 ms | 12 of 5,120 jump timings | loads, not played on |
| 001 over 020 (Mario alone, Mushroom Kingdom inn) | | 0.034 ms | total off by 4,328 | calculated |
Limit for a normal old file here (calculated): about 31 microseconds without help from the box height, 0.3 ms with it. Only 4 of 45 pairs compared have totals close enough. Another playthrough needs its own coin or item trade.

## Never-used slot (every byte FF)
FF in a story flag means "done", so the Swap flag and the whole world map come on by themselves.
| Pair | Inputs | Status |
|---|---|---|
| **001, Mario alone, level 1** | Shop next to the inn: buy the 3rd, 4th and 5th item once each (21 to 3 coins), save slot 1, power off and on, save into slot 2: wait 34 and Reset at 9060, or wait 16 and 9067. Cut 452, 3D4 = A7 | REAL, TOOL-ONLY, held a disproof check. One stopping point, 2 of 64 waits fit |
| Same file on to Smithy's Factory | Leave town, map Up, Left, Up, A, Up, Up, A = room 350, on foot to 220 | REAL, TOOL-ONLY, 3 of 3. No disproof run. Fights there not tested |
| 009, Mario and Mallow, level 3 | Rose Town item shop, pink shopkeeper, 2nd item once (id 28, 17 to 3 coins). Wait 72 and Reset at 9061, or wait 8 and 9046. Cut 44C, 3D4 = 86 | REAL, TOOL-ONLY, 3 of 3, the memory trick works. No disproof run |
| **001, two Resets** | Plain 001, wait 40, Reset at 9052 into slot 2 (cut 452, 3D4 = 86). Load slot 1, buy 3 Pick Me Ups, save slot 1, power off and on, any wait, save into slot 2, Reset at 8130-8920 (about 2 ms, height doesn't matter) | REAL, TOOL-ONLY, 3 of 3 |
- Swap with a never-used slot is **DEAD by hand** (calculated), see `ruled-out.md`.
- The FF part turns on the star flag (byte 466), so save boxes refuse in that file. The slot survives power off. A real star clears the flag when it runs out (FORCED, preset 029).
- A finished save into the slot uses it up for good. A Reset that is too early leaves it usable.
- Which memory has FF: BizHawk 2.11.1 yes. FXPak: yes when no .srm exists (firmware code read, not tested). Slots 2-4 of all 55 presets: yes. This Snes9x build: 60, no Swap. Original cartridge: UNKNOWN, see `../hardware/README.md`. 00, AA and 60 can't work, 55 could with another total.

## Two Resets over a used slot
015 over 016 and 012 over 016: see `worked-once.md`. Tower route (Bowser joins twice): `worked-once.md`.

## Not possible or no use
- 015 over 012 (769 stopping points, 1.9 ms) has no Swap. It is the proof setup that was hit by hand on a console: `../by-hand/steps-015-over-012-proof.md`.
- Cuts before 3D4 with files from different save boxes: Mario loads off the map and is frozen (FORCED, 010 over 013; 009 over 011, 012, 015).
- Monstro Town save: over presets 000-015 at most 0.08 ms with Swap on and some early story (calculated).

## Where the scripts are
Working folders: `save-reset-2026-12-24` (easier-setups/pair2.lua, corner-routine-015-alone, swap-by-hand, earlier-start-012-2026-12-25, two-resets-2026-12-25/scripts/rank.py), `no-bowser-swap-2026-12-25`, `never-used-slot-2026-12-25`, disproof runs in `smrpg-disproof-runs`. See `scripts/README.md` for which of these are in this repository.
