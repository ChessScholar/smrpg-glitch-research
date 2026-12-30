# Second check of the save box camera list (JP 1.0, Snes9x, Dec 26 2026)
Only the written steps were used (all_42_save_boxes.md and the 22:22 UTC table). Player: py/cam.py, py/batch.py (random timing), py/sweep.py (every jump frame), py/mon.py + mon2.py + mon3.py (Monstro Town). Trials: out/*.jsonl. Read them with py/summ.py.
Held: the 8 TAS route boxes, 457 of 462 real saves on the listed camera. The 5 others are all Forest Maze with B 4 frames early (236 instead of 235).
Frame count: 0 = B lands on the first frame where the box is lower. Good frames: Forest Maze -3..13, Rose Town inn (05F) -3..11, most others at least -4..11.
Wrong step: Booster Tower small room (0C9), good frames -17..-4, the box is at its top at -3..-1.
Bandit's Way 32 finished saves the same, fights stop the rest. Marrymore Chapel 49 the same, 7 misses.
3D4 (block height) is the only other byte that changed between saves: 9 values in the window, 45 at +4..+6. Four Mario's Pad saves with the same jump frame and different walks before were the same in all 0x800 bytes.
Test-only starts: Belome (party stats edited for the ghost fights, Mario put back beside the box), Tadpole Pond (preset 006 with an edited room number). Land's End used a save from smrpg-anycart-tas.
Not checked: 15 boxes, BizHawk, console. In the random tries Mario seldom left and came back before the setup, except where the steps say so.
