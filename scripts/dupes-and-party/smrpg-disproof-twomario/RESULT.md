# Fresh check of "two Marios in the front three" (JP 1.0), Dec 26 2026
Input: only two_marios_steps.md and preset 015 (MD5 c3f92b96...). Not used: scripts or saves of the test that found it.
Tool: headless Snes9x with a mid-frame stop (py/hook.py from smrpg-second-emulator), own driver. Whole run in one emulator.
Held: 3 of 3 full runs from power-on (seeds 1, 2, 3, random small timing errors in jumps and presses). Inputs were looked for with save states, then each full button list was played back from power-on in a new process: no save states, no memory writes, same end each time (py/replay.py N).
- Coins as written: 823 801 771 774, then 774 724 694 705.
- First Reset, cuts 453-59C (330), hit on try 1, 6, 3 at 30.14, 29.77, 30.37 ms after the game reads A. Second, cuts 3C8-59C (469), try 9, 2, 5 at 29.75, 29.89, 29.59 ms. Resets were aimed at random moments from 29.5 to 30.6 ms by script. All misses showed an empty slot.
- Miss signs: 26 ms = old file, no Swap. 33 ms = Swap, door open.
- Party: 0 4 3 2 2 2, save + Reset + load 0 4 3 2 2 0, trade 6-5 and 2-5: 0 0 3 2 4 2, save + Reset + load 0 0 3 2 4 0 (three Marios).
- Fight in Booster Pass: own turns and own HP for each Mario. EXP: x2 with two Marios (36 against 18), x3 with three (27/9, 51/17, 24/8). After a fight both show one HP. Saved and loaded after the win.
Not checked: route A (Peach), by hand, BizHawk, odds for a person.
Missing in the steps: first Tower visit starts with a long scene; Part 5 B step 1 needs a save block (used the Moleville inn); after the last save and load the extra Bowser is a third Mario.
Run states and button lists: st/r1_end, r2_end, r3_end.
