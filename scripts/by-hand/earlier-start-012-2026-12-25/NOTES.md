# Earlier starts and never-used slots for Swap without Bowser (JP 1.0, Dec 25 2026)

Private copy `smrpg-hunt-earlier` (Snes9x scripts in `scripts`, BizHawk SubBSNES in `bz`, rewind off, 1 emulator).

## Result
New save = preset 012 (LV 4, 2 stars, before Punchinello). Old save = after Bowser joins (LV 5, 3 stars). Both at the Moleville inn block with the corner routine from `corner-routine-015-alone`.
The old save was made from preset 016 (same playthrough as 012) with buttons: buy Mega Cape 2C, sell Mid Mushroom 61 and Work Pants 2B, 823 to 822 coins.
**Not done: playing from 012 to Bowser.** So "012 alone" is one playthrough on paper, and ChessScholar's own play needs its own trade (`trade012.py`).

- Real Resets: same jump height = 48 in a row (cuts 3C7-3F6, 0.124 ms). Other height = 14 (cuts 3C7-3D4, 0.036 ms).
- From power-on, buttons and one Reset, no save states: instructions 10088, 10095, 10110, 10116 all gave LV 4 / 3 stars, three members, Swap line, Swap screen with 3 members. Instructions 10072 and 10078 were too early: the window can start about 11 instructions later than from a save state.
- Byte 3F6 ($7006) stops the window. It changed when a field enemy was touched (presets 002 and 014), and stayed 26 from 012 through Punchinello to 014. If it stays 26 to the end the window is 56 cuts, up to 3FE (calculated).
- No script takes Bowser out of the party (US scripts, all 4,096 events, command 36: only joins, plus Peach leaving in 720 and 3598). Direct memory writes were not looked at.

## Never-used slots
- One Reset: 1 instruction, needs a matching jump. Cuts 3D6-3D8 count as one because 3D6 and 3D7 are always FF, but the sum is off by 25,000 to 30,500 there in all 55 presets, and bags can only move it by about 11,000.
- Two Resets: first landing 42E-452 (37 cuts, 0.095 ms). Each landing leaves another sum, about 255 apart, so without reading the card every trade on a list of 37 needs about 15 tries.
- Any Reset after 452 uses the slot up, and a failed slot looks the same as a good first landing. Best case 1.5 to 7% per slot, and only by aiming so early that it takes tens of thousands of tries or more.
- Three or more saves can't leave byte 452 at FF and set byte 466: every save writes from byte 0 up.

## Other starts (paper, `runs.py`: longest stretch if both saves are at one block with the same jump, camera and facing)
| New save | Longest stretch | Remarks |
|---|---|---|
| 015 | 125 cuts | the running setup, no visible hit |
| 012, 011 | 48 | visible. 011 also needs Croco 2 |
| 001 (over 020, same inn) | 43 | visible, Mario alone, whole game up to Bowser to play |
| 013, 014 (Mines block) | up to 48 at one block, not checked | 013 is already LV 5, so a hit looks like "too early" unless Mario is LV 6 later |
| any other | 14 without matching jump | about 1 in 780 |

## Human-like count
24 jumps (one press, spread 2 frames) on 3 hand-like copies of the old save, then random Resets (gap A to Reset 37.7 ms, spread 10 ms, random pad phase): **14 hits in 3,838 tries, 1 in 274**. The formula says 1 in 401 (264 / 401 / 739 for a spread of 5 / 10 / 20 ms); the jumps matched 10 of 24 times here.
Other results: 1,592 too early, 1,589 too late, 643 empty. Every valid LV 4 / 3 star file was a hit. Slot 1 was put back by the script, not by copying slot 3. Scripts mf2.lua, mf3.lua.
Sum check (FORCED, hand-built file, one boot): coins +3 in the old save and a cut at 300 hex gives LV 4, 3 stars, 4 members.

## Presets 012 and 016 on one card (follow-up, STEPS_012_016.md)
Card = plain 016 in slot 1, plain 012 in slot 2, slots 3 and 4 empty. Whole written setup and tries in BizHawk with buttons, from power-on, no save states loaded, no memory writes after the card is in (scripts st.lua, s1.lua, s2.lua, loop.lua, full.sh).
- Trade by buttons: 823, 801 (buy 2C), 811 (sell 61), 822 (sell 2B). All three copies of slot 1 have 48 passing cuts, 3C7-3F6, against slot 2 when the heights match.
- Run 1: jumps human-like, Resets random between 29.0 and 29.6 ms (from try 9: 29.2 to 29.45). Hit on try 11 at 29.320 ms, heights 45/45. File select LV 4, 3 stars; Swap line there, 3 members on the Swap screen. The other 10 were empty; slot 1 was put back from slot 3 each time, as written.
- One load can refill two slots: save, B once, keep Up held, same jump, save on the next slot (tested once, both copies keep the 48 cuts).
- Time: Reset to file select 12.8 s with Start mashed, A on the file to landing 1.7 s, landing to save menu 1.2 s (measured). One try with the average repair about 33 s, preset 015 setup about 49 s (menu and X menu time estimated). With 1 in 270-400 against about 1 in 190 (calculated) the total time is about equal or longer: 2.5-3.7 h against 2.6 h.
- Runs 2 and 3 (run2.log, run3.log; other random numbers, Resets random between 29.22 and 29.42 ms): hits on try 4 (29.242 ms, heights 45/45) and try 1 (29.353 ms, 45/45). So 3 of 3 whole runs from power-on. With equal heights 29.228 and 29.395 ms missed, so the window is about 29.24-29.36 ms after the game reads A.

Log entry:
- REAL (JP 1.0, BizHawk, whole runs from power-on 3 of 3 with scripted Reset aim; HUMAN by calculation, about 1 in 270 to 400 tries), needs a disproof check and a console try: Swap without Bowser from plain presets 016 (slot 1) and 012 (slot 2), no play and no fights. Corner routine on both, trade on 016: buy 2C, sell 61, sell 2B (823, 801, 811, 822 coins). Reset 29.24-29.36 ms after A while saving slot 2 over slot 1.
  A hit shows on file select as LV 4 with 3 stars. Total time by hand about equal to 015 alone or longer. Steps, cards, logs: save-reset-2026-12-24/earlier-start-012-2026-12-25, STEPS_012_016.md.
