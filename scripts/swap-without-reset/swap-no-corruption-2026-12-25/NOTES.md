# Swap (いれかえ) without Bowser and without save corruption, JP 1.0

Dec 25, 2026. Question: can Swap be turned on without Bowser, with no Reset during a save and no mixed save file?

**Answer so far: not found in the places listed here.** One new bug was found that can flip the Swap flag, but only by editing the game in the emulator. No normal way to trigger it was found.

Rules used: JP 1.0, vanilla cartridge, save states only. Nothing below is REAL.

## New: "object number 56" writes on the Swap flag (FORCED)

- Room scripts can say "move object number X", with X read from memory `$70A8-$70AB` (event commands 10-13, code C0:3ECF). The game never checks that X is a real object.
- Numbers from 14h up become a slot at 40:2000 + 60h x (X - 0Dh). Number 38h (56) lands on the story flags. The low byte of a script address is then written on `$7062`, the byte that holds the Swap bit (bit 2).
- Test: save 025, Swap bit cleared, event 3126 replaced in emulator ROM memory with "X = 56, move object X". `$7062` changed in 8 of 8 runs, always to the predicted byte. The Swap bit came on in 4 of 8, because it depends on where the script sits in the ROM. Controls with X = 15h, 36h and 37h: no change in 24 of 24.
- Side damage each time: `$7049` = 0, and `$7050-51` and `$7056-57` overwritten.
- What it would take: a script that uses X without setting it, or sets it from a value that can reach 56.

### Scripts followed (code only, `trace56.py`)
- 259 events use or set these bytes. Largest constant found is 27h. The FC-FF and 30-43 values listed for event 3363 come from a loop the tracer could not bound, not from a constant in the script.
- X left over from an earlier script (read before being set): events 260, 278, 533, 1010, 1556, 1699, 1720, 1877, 3074, 3143, 3338, 3360. In 3074, 3338 and 3360 a "create NPC" command just before probably sets it (not checked).
- X taken from a script variable: 1745 (`$7024`), 1570, 1571 and 1573 (`$7026`, `$7028`), 1553 (`$702A`), 1830 (`$703E`), 3338 (`$7034-$703C`, all filled by the same event just before).
- Not followed to the end (too many paths): 1571, 1709, 3363, 3478. Events 3355 and 3372 were only partly read.
- What would open this up: entering one of those rooms without its entrance event, with a value of 56 left in the source variable. No such route is known.

## New: command FD 41 / FD 42 lets touches through while a script runs (code only)

- `$3176` = 2 lets floor and touch triggers start while another script is still running (gates C0:828B, C9:8143). It is set by event commands FD 40, 41 and 42 (values 0, 1, 2), code C0:44EC.
- Events that can end with it still on: 282, 500, 502, 537, 1358, 1360-1363, 1370, 3372, 3733. Rooms: 0, 55, 61, 83, 84, 97, 98, 121, 125, 192, 194, 258, 369, 416, 438, 449 (282 is used in more rooms than were printed).
- Not tested in the emulator. None of the printed rooms is 232, where Geno joins, so it does not help Swap as far as seen. It may help other skips: two triggers at once in those rooms.
- Room loads set it back to 0.

## Closed here

| Idea | Result |
|---|---|
| X menu on the world map | DEAD. The map loop C3:7E52-7E7D never reads X. Saves 006, 008, 028: X pressed twice on the map, nothing changed |
| Bad value in the "room change waiting" spot `$3115` | No fault found (code). All 7 writers read; the matching record is always set in the same frame |
| Making the party smaller after Bowser joins | Not found (code). All writers of the party size read |
| Swap cursor running off the list with 4 or 5 members | DEAD (code). Down stops at size - 4, right is clamped |
| Another menu with the same endless cursor | Not found. Byte pattern scan of banks C1, C2, C3, not a proof |
| Mine cart ride changing the flags | Not found, 3 of 3 full rides (FORCED start, save 025, Swap bit cleared). No input 12,802 frames, two random button sets 15,786 and 14,020. Only `$7030-$7033`, `$7107`, `$7110`, `$7111` changed, all after the ride |
| Mine cart and menu code (bank C3) writing the Swap flag directly | No direct store found. 13 block moves into bank 40 were not read |
| Endings of long fights | 41 of 61 seen (FORCED, enemies at 1 HP), flags unchanged in all |
| Debug room 000 | Can add Bowser, but no script there was found that sets Swap. Events 3805, 3812, 3861-3865, 3868 not read |

## Not covered

Replaced by the "Still not covered" list in round 2 below. The 20 fights and the unread events were closed there.

## Corrections to older notes

- `swap-no-reset-2026-12-25` calls FF:A000 "probably the mine cart". It is the credits (wait type 9, command FD 67). The mine cart (FD 4E) runs in bank C3.
- The mine cart does not park the story flags at 7F:6000. They stay live at 40:3000. Older tests that watched the parked copy during the ride prove nothing about the flags.

## Files

`smrpg-hunt-nocorrupt\scripts`: `force56.py` (object 56 test), `trace56.py` (script tracer), `cart3.py` (cart ride), `longend.py`, `longend2.py` (fight endings), `wmx.py` (world map X), `curs2.py` (cursor scan), `w40.py` (bank C3 stores).

## In short (as written for the log)

- **Swap without Bowser and without save corruption (JP 1.0): not found** in world map X menu, `$3115`, party size writers, other menu cursors, 3 full mine cart rides, 41 of 61 long fight endings.
  Left: 20 fights that never ended, skipping Geno, object number 56 below. See glitch-research/swap-no-corruption-2026-12-25/NOTES.md.
- **Object number 56 writes on the Swap flag (JP 1.0): FORCED** (emulator ROM edit, save 025, event 3126). `$7062` hit 8 of 8, Swap bit on 4 of 8, controls 0 of 24.
  No normal route: 259 script events followed by code, largest constant 27h, four events not followed to the end.
- **Touches allowed during a running script (`$3176`, commands FD 41 / FD 42, JP 1.0): IDEA**, code only. 12 events can end with it still on.
  Not in room 232, so no help for skipping Geno as far as seen. Could be tried for skips in the rooms listed in the notes.
- **Correction (JP 1.0):** FF:A000 is the credits, not the mine cart. The mine cart keeps the story flags live, so old tests of the parked copy during the ride do not count.

---

# Round 2 (Dec 25, 2026, evening), JP 1.0

12 separate code readings, plus emulator tests.

**Answer: still not found.** No way to turn on Swap without Bowser, or to use its endless cursor, without save corruption was found in the places listed here. Two small fight oddities came out of it.

Per-topic notes with code addresses: `smrpg-hunt-nocorrupt\deep\` (snapshot, window, iram, engine, tables, modules, geno, fightout, lead-checks, store7f, irq, assumptions, rechecks).

## Two small fight oddities

**1. Losing the wrong-portrait fight in Booster Tower is not a Game Over. REAL, HUMAN, JP 1.0. No use found.**
- Start: save 017 (Booster Tower), walk into the portrait room (room 195) with buttons, nothing edited.
- Inputs: stand below a wrong portrait, Up, A. Lose the fight (B, B to defend every turn, 9,600 to 14,800 frames).
- Result: back in the room, the puzzle starts over, the three fighters have 1 HP. 5 of 5, once at each of the five portraits that are wrong as a first pick (events 1332-1336). Bowser in reserve keeps his HP.
- Cause: events 1332-1337 never look at the fight result (code 1EE146-1EE19E). Control (save 025): losing two other fights went back to the last save.

**2. Running from the guard on the Bean Valley beanstalk counts as beating him. Start FORCED, then buttons only, JP 1.0.**
- Rooms 379 and 380, event 3681, pack 92. Run works about half the time per try (code).
- Inputs in 379: walk to (224,402), the vine lifts Mario to height 160. Hold B 4 frames and steer to the guard at (192,410). In the fight: B, Down, B.
- Result: 3 of 3 in room 379 and 3 of 3 in room 380. The guard is gone for good, also after leaving by the real way and coming back, and the climb goes on. You only miss his EXP, coins and item.
- Why it is not REAL yet: Mario entered the room through a patched trigger from save 025, because no save near there was used. Use: saves two short fights.
- Two quick web searches did not mention either oddity. That is not proof they are new.

## Kero Sewers pipe to Land's End (room 401): no way out of the pit found

This would skip a big part of the story with Mario and Mallow, so it got the most tests. All starts FORCED (save 005, Mario placed on the pipe top in room 301).

- The ledge is at height 64. A floor jump rises 45.5. The highest jump from the trampoline is 67.5, but Mario is above 64 only for the first 62 units and the ledge is about 145 units away.
- The chest floats, its top is 72 to 76, so Mario is 4.5 short of standing on it. The Shy Guy's top is always 78.
- If Mario is put on the chest by an edit, a running jump does reach the ledge. So 4.5 units are all that is missing.
- Standing on the trampoline is itself FORCED: normally it always throws Mario back up the pipe.
- Also tried: steering in the arrival fall (no control), the X menu during it, 362 timed arrivals to land on the Shy Guy, fights in mid-air, running from the Shy Guy, 981 random tries.
- Reopen if anything gives Mario 5 more units of height, or a fight that ends with him standing in mid-air.

## A fight's random numbers mixing with the frame interrupt: not seen

- Code: the frame interrupt in a fight uses the same memory as the fight's random number routine (C2:B2C6, C2:05FB, C1:0E02 against C2:903C). An interrupt in the middle could make a random target point at junk memory. No lock was found.
- Test (`race.py`, FORCED fights, hook in the emulator's ROM copy): where the fight code stands at each interrupt, all 256 packs, 183,046 frames, random buttons. It was inside the random number code 0 times. Nearly always it was already waiting for the next frame; only about 30 interrupts hit real work.
- So: real flaw in the code, no case found where it happens. It would not reach the Swap flag directly anyway.

## Closed in round 2

| Idea | Result |
|---|---|
| The 20 fights that never ended | Closed by code. All 20 end by HP 0, a scene that removes the monster, or one script exit. None of their scripts writes flags, coins or stats. In the emulator one more ended (pack 182), the other 19 were not seen ending |
| Party and flags getting out of step (doors, menus, fights, Game Over) | Not found. They are always stored and loaded together |
| Block moves into bank 40 | 13 read, none touches 40:3000-30FF |
| Party getting smaller after Bowser joins | Not found. All 14 uses of the party command listed, only Peach ever leaves |
| Stopping event 1331 between Swap and Bowser | DEAD (code). The commands run in one go |
| Reaching Bowser without Geno or without Mallow by scripts, doors, inns or the map | Not found. A from-scratch reach check stops at Geno's and at Mallow's scene. Walls and heights are not in that check |
| Stores with bank 7F as target reaching the parked flags or the save image | Not found. 151 stores in C9 and the leftovers in C0, C1, C2 and FF bounded |
| Fight interrupt and job pointers | Always set before use, the last job is always waited for |
| Tutorials that press buttons by themselves | They go through the normal menu code. Worst case is one used item |
| Controller 2 | Does nothing. All memory compared with it idle and mashed in menus, field, fights, power-on. Minigames by code only |
| Left+Right or Up+Down together | Cancel out. Saves 002, 010, 013, 028 |
| Debug room 0 scripts 3805, 3812, 3861-3865, 3868 and events 3355, 3363, 3372 | Read. Nothing for Swap |
| Fights where a loss or an escape goes on without a check | All 158 fight commands scanned. Unintended ones: the portraits and the guard above. The tutorial fight 1396 and the Forest Maze ambush 1556 also lack a check (code only, not played). None sits on a party or story gate |
| Movement scripts 486, 15, 400 of Geno's room and the sleep mushroom event 2424 | Read. None moves Mario past Geno's trigger |

## New code facts

- Menu commands FD 4A, 4C, 4D, 4E, 65 and 67 step back one byte instead of two while the X menu is opening (C0:4675, C0:4A33). A real bug, but no normal place where the X menu can be opening at that moment was found.
- The new game setup writes FF over the save image, also over its Swap byte (C2:98F3). It is never loaded: a full save slot is copied over it first.
- Beetle Mania bought but never played replaces the next menu tutorial with its own text (C3:15A2). In Bowser's join scene that should give a free X menu. Swap is already on there, so no use known. Not tested.

## Still not covered

1. Walking or clipping past Geno's floor trigger in room 232. Only tests say no, not code. This is the assumption everything rests on: the trigger on the far side (event 2437) never checks for Geno, so getting past would give a party of 3 with Swap on. See `bowyer-trigger-2026-12-24`.
2. Object number 56 from event 3363 in Bowser's Keep (after Bowser joins, so not useful for an early Swap).
3. Overlapping touches (`$3176`) in the rooms listed in round 1. 
4. Most stores of the menu code in bank C3 and most fight handlers run by the second processor.

## Corrections from round 2

- `$70A9` and `$70A8` are also written by code (C0:9620, C0:3CAA), not only by scripts. The numbers stay below 56.
- C3:A7CB is not a block move. The real one is C3:A7D6.
- C2:A01E is the star EXP routine, not a scene that touches flags.
- The chest and Shy Guy heights in room 401 were swapped in an earlier draft. The ones above are right.

## Files

In `smrpg-hunt-nocorrupt\scripts`: `race.py` (interrupt test), `pad2.py` (controller 2), `lr.py` (opposite directions), `lossscan.py` (loss and escape scan), `stuck.py` to `stuck3.py` (20 fights), `pit0.py` to `pit11.py` (pit), `bean1.py` to `bean4.py` (guard), `port1.py`, `port2.py` (portraits). In `deep`: `verify2_*.py` (the fresh check).

## In short (as written for the log)

- **Swap without Bowser and without save corruption (JP 1.0): still not found** after 12 code readings and emulator tests. The 20 fights that never ended are closed by code. Closed list and what is left: glitch-research/swap-no-corruption-2026-12-25/NOTES.md, Round 2.
  Main thing left: getting past Geno's floor trigger in room 232 (event 2448). The far trigger 2437 never checks for him, so that would give Mario, Mallow, Bowser with Swap on.
- **REAL, HUMAN (JP 1.0): losing a wrong-portrait fight in Booster Tower (room 195, events 1332-1336) gives no Game Over**, the fighters come back with 1 HP. 5 of 5 from save 017, buttons only. No use found.
  Inputs: Up, A at a wrong portrait, then B, B every turn until you lose. Cause: the script never checks the fight result.
- **Running from the beanstalk guard (rooms 379 and 380, event 3681) counts as beating him (JP 1.0).** 3 of 3 in each room, buttons only after a FORCED room entry from save 025. In the fight: B, Down, B. Saves two short fights.
  Missing for REAL: the same from a normal save near Bean Valley.
- **Not found (JP 1.0, FORCED starts): a way out of the pit in room 401** (Kero Sewers pipe to Land's End). Best jump reaches 67.5, the chest top is 72 to 76, and from the chest the ledge can be reached. 4.5 units short.
  Reopen if something adds height there.
- **IDEA, not seen in 183,046 frames of all 256 packs (JP 1.0): the fight interrupt changing a random number while it is made** (C2:B2C6 against C2:903C, no lock). Could aim a target at junk memory. Test: scripts/race.py.
- **DEAD (JP 1.0): controller 2, and opposite directions pressed together.** Memory compared, nothing but the button copies changes. Minigames checked by code only.
