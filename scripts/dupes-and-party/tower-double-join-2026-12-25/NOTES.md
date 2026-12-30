# Swap without Bowser through the Booster Tower scene (JP 1.0, 2026-12-25)

**Result:** works with buttons and real Resets from preset 015 alone, played through once in the emulator. About 159 tries in total against 207 for 015 alone, but the time by hand comes out nearly the same (estimate), it has more steps, and it ends with a party of 6, where the endless cursor (memory trick) does not work. Steps: `STEPS.md`.

## How it works
1. **Bowser can join twice.** His scene (event 1331) is only blocked by save byte 59C (objects #1 and #2 of room 202). $7053.6 and $7053.7 don't block it. 59C is written about 1.2 ms after the party. After-Bowser saved over before-Bowser with a Reset at cuts 453-59C gives Bowser, Swap on, and the scene not done yet.
2. **Only 5 party places are saved**, but the size is saved in full. With 6 members the 6th comes back as Mario after a Reset and load. Swap puts each Bowser in place 6, and save + load removes him.
3. **The party can't get back to 3.** The size never drops on a load, and only events 720 and 3598 remove anyone, only Peach, after she joined. 4 is the minimum after the Tower (code).

## Measured (BizHawk, real Resets, buttons only, no edits)
| | 015 alone | Tower, first Reset | Tower, second Reset |
|---|---|---|---|
| Cuts that pass | 125 | 330 (453-59C) | 469 (3C8-59C) |
| Window after the game reads A | 29.26-29.58 ms | 29.62-30.46 ms, swept: all 6 points inside hit, 7 outside didn't | 29.26-30.46 ms (calculated) |
| Random Resets, gap spread 10 ms | 33 of 7,849 | 99 of 7,759 | 64 of 4,083 |
| Raw rate | 1 in 238 | 1 in 78 | 1 in 64 |
| Same jump luck for all (38 of 110 jump pairs had equal height) | 1 in 207 | 1 in 95 | 1 in 64 |

The raw rates used 30 to 40 stored jump pairs each, and those sets had different shares of equal heights (28%, 43%, 33%), so compare the last row. The model behind it fits all three raw rates.

## Time by hand (estimate, `scripts/timecalc.py`)
| Gap spread / Reset to file select | 015 alone | Tower route |
|---|---|---|
| 5 ms / 7 s | 84 min | 84 min |
| 10 ms / 7 s | 130 min | 125 min |
| 10 ms / 12 s | 171 min | 156 min |
| 20 ms / 12 s | 318 min | 282 min |

Assumes 13 s to walk to the Tower and look, and 12 minutes for the extra scenes, shop trip and copies. The seconds per step are guesses, not timed on a console. The setup shared by both routes is left out.
Why the gain is small: a hit and a "too late" look the same on file select and in the X menu. Only the Tower door shows it (closed = hit, open = too late). Aiming at 35 ms, about 4 in 10 tries are too late. No quicker marker found in the inn room or the street (saved room changes and presence bits of rooms 102, 108, 336-341 checked).

## The one full run
Preset 015 -> pass, corner save, Tower scene, trade, corner save (Snes9x, buttons) -> first hit on try 3 (BizHawk) -> scene, trade, copies (Snes9x) -> second hit on try 2 (BizHawk) -> scene, 3 rounds of save and load (Snes9x). End: Mario, Mario, Geno, Mallow, Mario, Mario, Swap in the menu.
Resets in this run were aimed by script at 29.1-30.8 ms, not random. The save card was carried between the two emulators. The walking was found with save states in Snes9x, but only buttons were used. Cards of every stage are in `cards/`. The 3 full runs were not done.

## Earlier ideas
- Event 1331 giving Swap but not Bowser: DEAD (code). Ops 48-50 are set $7062.2, set $7053.6, join, back to back. The join (C0:B5B6) has no failure path.
- Skipping Geno: at most 144 cuts, his scene (2448) also opens the map past Rose Town. Skipping Mallow: at most 173 cuts, then everything up to the Tower without him. Peach twice: Marrymore 117-122 cuts, Mushroom Kingdom at most 139. IDEA or worse, not built.
- Indirect writes to $7062: not found in long stores and block copies into bank 40 or $70xx-based stores in banks C0-C4 and C9. C3 code with direct-page pointers was not fully covered.

## In short (as written for the log)
- Works once with buttons + real Resets (JP 1.0, emulator, not yet 3 in a row, so not REAL; HUMAN by calculation): Swap without Bowser, party of 6, from preset 015 alone. First Reset 0.85 ms (cuts 453-59C, 1 in 95), second 1.2 ms (3C8-59C, 1 in 64). Time by hand about equal to 015 alone (1 in 207), no endless cursor. Folder glitch-research/tower-double-join-2026-12-25, STEPS.md, cards/.
- Tower scene replay: only save byte 59C blocks Bowser's join. Members in 6th place turn into Mario on load. DEAD (code): shrinking the party below 4 after the Tower.
- DEAD (JP, code): event 1331 setting Swap without the join; any script removing Bowser; Swap cursor past the end with 4 to 6 members.
- DEAD (JP, FORCED test): Peach joining twice at Marrymore by a wide window (usable cuts about 3C3-43C).
- IDEA (JP): each repeat of the scene adds one member for about 1 in 64 tries. 8 members before Marrymore would make Peach number 9, the party of 9 that was only FORCED so far.
