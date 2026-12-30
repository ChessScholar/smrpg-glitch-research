# geno: past Forest Maze without Geno (JP 1.0, code reading only, nothing run)

## Ideas written before starting, and what would prove each wrong
1. Trigger 2448 counted as already entered. Wrong if nothing remembers a cell.
2. Height or cell rounding (negative height, 8-bit cut). Wrong if z is clamped.
3. Fight, warp or exit on the same frame as the trigger. Wrong if the frame order leaves no gap.
4. A script of another room still running in 232, so the trigger is ignored. Wrong if room changes stop all of them.
5. $3176, $316C, $3113, $3178 left over from a fight, star, menu, Game Over. Wrong if cleared or if the gate stays open.
6. Reach the far side another way: inn, star road, sewers, map. Wrong if a search with 2448 and 2437 removed never gets past.
7. Silly: use a fled enemy as a step. Wrong if it is not solid, or too short.
8. Silly: stand on a trampoline or save block without setting it off. Wrong if touching it is checked again later.
9. Silly: an object of room 232 carries Mario over.

## Trigger 2448, exact
- C0:826F gate: $3115=0; $3178 not 0 or $3180=1; $316C bit 4 clear; $316C&0Bh=0 or $3176 not 0. C9:8143-8148 then wants $316C&0Bh=0 or $3176 = 2 exactly.
- Same event skipped only while thread 1 runs it (C9:818F-819B). Height C9:BE7F-BEB9, $D2 from C9:7E8D-7E95.
- Order: C0:05CD timers, trigger check, C0:0601 scripts, C0:0612 movement. Warp leaves early at C0:0609-060C.

## Closed
- 1: no remembered cell (C9:818F-819B, room change clears at C0:0B0D-0B2E).
- 2: Mario's z can't go negative, C0:12A1-12AF sets it to 0 and lands him (Mario goes through it, C0:0E99-0E9E).
- 3: scripts run before movement, warp leaves early.
- 4: all 180 op 40 uses carry the stop flag, C0:BAEF-BB28 stops them. Op 44 only starts short star/flower timers.
- 5: C0:0B19 clears $3176. $3178 opens both gates (C0:14B4, C0:8274). Star is timer 3 + $7076.0, triggers go on.
- Shared inn event 273: town flags set only at that town.
- Fled enemy as a step in rooms 225-233: no new floor event, exit or object comes in reach (geno_step.py).
- Pit of 401, fled enemy as a step: the Shy Guy floats at z 48 (no gravity: group byte 1 = 40h, C0:8C9A-8C9F; no FD 02 in movement 714), top 70. Too high from the floor, and 2.5 px too high from the trampoline.

## Search result
With 2448, 2437 and the later-town inn edges removed, the only link from early rooms to late rooms is the Kero pipe L301 -> L401 -> L270 -> L142 -> L141 -> L139 -> L138 -> L137 -> map stop 37. It gives neither Booster Tower nor Bowser, so no Swap. It would skip from Kero Sewers to Land's End.

## Lead 1: the pit of room 401 is not sealed
Old note: "floor 0 pocket, exit at 64, jump 45, dead end". That search had no objects in it.
- Trampoline (29,35): 22 px high, solid (npc 100, group byte 2 = 40h). Chest (28,31): z 48 to 66, bobs 2 px each way, solid, answers only from below. Floor 64 at (27,28), (26,29).
- 22 + 45.5 = 67.5, chest top 64 to 68. Then 66 + 45 easily reaches 64.
- Boxes (C0:84DE-84FC, C9:C8A1-C8DC, C9:CC5C): about 50 units to cross, running gives 8 a frame, so 7 frames (walking 13). Rise is 44 px or more on frames 11 to 16 (C0:17FA).
- Landing on the trampoline normally starts event 1582 (back to Kero). The touch is refused while a script runs: C9:CCE5-CCFF. It is not asked again while he stays on the same object: C9:8655-8671, C9:843A-8443.
- Floor event 1819 at (29,37), one cell below the trampoline, does "pause, wait while Mario is in the air" (C0:4358) and has no button lock before its text. So: jump over that cell and land on the trampoline. The text opens with Mario standing on it at z 22.
- 1819 works once per visit ($7043.0). Retry: trampoline back to the pipe top, Down again.
- Arrival: event 65 with $7049.0 on bounces Mario off with buttons on (35 FF), it does not warp him.
- Blocks at (22,27) and (23,26) on the way out are 20 px high. The top one (event 1591) drops into the pit and becomes a 20 px step: 20 + 45.5 = 65.5.
- Floor maps: 401 exit (26,80) -> 270 trampoline 1589 -> 142 -> 141 -> 139 -> 138 -> 137 -> 1601 -> map stop 37. Not checked: every script on the way back.

## Lead 2: the pipe in 301 without a forced star
Ledge 176 at (6,101)/(6,102), pillar 224, 3 px short.
- a) Boo as a step. Touch event 16 -> run -> event 24 -> movement script 2: no touch, stays solid ($707C.1 clear skips 0C 50), about 64 frames. Boo floats at Mario's z + 14 (within 8 px, movement 60), 22 px high: top 28 to 44 above him.
- b) Touch a Boo in the air above the save block, land in the fade-in (about 8 frames, touch refused at C9:CCD8-CCDD).
- c) Real star from room 59: timer 3 is not stopped by 3135 (4600 = timer 0, C0:4597) nor by the room change list. 600 frames in all. Walking time not worked out.

## Corrections
- Triggers during a script need $3176 = 2 exactly, not just non-zero (C9:8146).
- kero-sewers-pipe-dead-end.md and log line 11: "sealed pit" left out the objects.
- Log line 35: 3135 stops timer 0 only.
- 3072 is the general item box script, not a Volcano one.
- The first note here said the Shy Guy is a 22 px step on the floor. Wrong, it floats.

Helpers: geno_step.py (fled enemy step scan), geno_path.py, geno_map.py, geno_locs.py, geno_jump.py, geno_inn.py, geno_find.py, geno_run*.py.
