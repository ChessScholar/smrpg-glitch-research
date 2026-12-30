# Same save box height every time (JP 1.0), notes
Harness: Snes9x in Python, private copy of smrpg-savebox-cam. py/tab.py = B frame against saved height, py/load.py = held directions, py/floor.py = floors, py/buf.py = door fade.
- Mario lands ON the box from above (feet 325-441 = 20.3-27.6 px up), 22-25 frames after the jump. Then he is pulled up 28 frames x 128. 3D4 = low byte of that.
- After a load he drops onto the box at f205 (after the A press on the file), is hopped off by a script, and is free at f239. Buttons are masked until then.
- Moleville inn, U held, B at f239..: 49 47 46 45 45 45 46 47 49 4B 4E 51 55 59 5E 63 (same as the Dec 25 table).
- DEAD: B pressed during a door fade (inn from 06C): not stored, first jump is on the first free frame + new press.
- DEAD: held direction during the load drop (9 directions): the drop is not steered.
- DEAD (survey of 42 boxes, position poked): no box has a walkable floor 20 to 28 px above its own floor within 32 px, so he can't walk onto it.
- DEAD: B or X pressed while entering a room from the world map (Mario's Pad): not stored. B in mid air: not stored either. Only the X menu closing stores a press.
- DEAD: walking onto the box from the 16 px ledge beside it (Moleville inn up-right, Rose Town inn down-left): no step up, 6 + 4 directions x 16 moments.
- LEAD: Kero Sewers entrance (03E) has a 63 px high spot right beside the box (up-left). Falling off it onto the box would need no B press. floor2.py, out/floor2.txt
- KEY FIND: inn beds bounce Mario by themselves (event 263, every floor trigger on a bed at z 16, "jump" speed 60): Rose Town inn 05F/060, Moleville inn 151, castle 148. A held direction then carries him, no B press. Needs a start on the bed: sleeping at the inn wakes him ON the bed (event 273 -> 060 at box +128,0; 151 at box +160,-16) after a fresh room load, so box phase is fixed. To test: does the chain bed -> box land and give one height every time.
- NOT an option: 12D pipe top beside the box (event 1582 from room 191) runs once only.
- Inn beds, result: DEAD as a fix. Sleeping at the Moleville inn (stand box +69,+28, up-right, A, yes, 10 coins) works, but Mario stays asleep until B is tapped (event 286 waits for a new B press), so a timed press is back. The bounce itself is real: bed at z 16 throws him up to 51 with only a direction held.

## Wrap-up Dec 26: everything is summed up in ..\swap-read-save-file\STATE.md (rooms table, odds with a prepared old file, next test)
