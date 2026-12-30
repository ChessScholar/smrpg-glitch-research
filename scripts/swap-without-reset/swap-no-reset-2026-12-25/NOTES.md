# Swap without a Reset, notes (Dec 25, 2026, JP 1.0)

**Question:** can the Swap screen (いれかえ) be used while Bowser is not in the party, with buttons only and no Reset or power-off during a save?

**Answer so far:** not found in the places listed below. The search is not finished. The best lead is the parked copy of the story flags during fights.

Labels: IDEA = untested, FORCED = needed edited memory, REAL = buttons only 3 times in a row, DEAD = ruled out with a reason. All tests ran in Snes9x from save states.

## Best lead: fights park the story flags somewhere else
- The Swap flag is `$7062` bit 2, live at BW-RAM 40:3062. It is read only at C3:157B, when the X menu is built.
- Fights reuse 40:2000-37FF for animation objects. C0:094F first copies 40:2000-343F to 7F:6000-743F, and C0:0997 copies it back afterwards. So during a fight the Swap flag sits at **7F:7062**.
- **FORCED:** setting 7F:7062 bit 2 during a fight carried over to the live flag in 5 of 5 fight states. In the one state where the X menu was opened afterwards (JP_002b1_1, Mario and Mallow), Swap was in it. The control without the edit had no Swap.
- In 2 of the 5 states (JP_010b2_1, JP_005b1_1) A-mashing lost the fight. The flag did come back on, then Game Over reloaded the save and turned it off. So the fight must be won or run from.
- **No natural cause found.** 41 fight states (35,952 frames) showed no change in 7F:5000-76EF. 58 more fight runs with specials and items (about 185,300 frames) changed only `$7040`, the fight result, which is meant to change. These were ordinary fights, no bosses and no minigames.

## Checked and closed
- **Other code that writes the flag:** not found in about 108,000 instruction starts across banks C0, C1, C2, C3, C4 and C9. Limits: some data was misread as code, jump tables were guessed, some jumps through RAM were not followed, and a few pointer writes in C3 were not proven one by one.
- **Other ways into the Swap screen:** only menu entry 7 (table C3:1862) points to C3:61EE. No branch into it was found.
- **Leftover cursor or pick:** both are cleared at C3:61FC on every opening. DEAD by code reading.
- **Leftover 5th member id after Peach leaves:** DEAD by code reading. With 4 members the cursor cannot reach place 5 (C3:630A, clamp at C3:632C).
- **Peach joining twice at Marrymore (event 668):** no permanent flag guards it, only the hidden objects in room L154. FORCED replay: 3,328 moves with A in 437 positions started nothing. There was no positive control, so this is weak.
- **Bringing those hidden objects back:** no script command found that reaches the object bits of L154 or L202.
- **Star level-up:** one buttons-only replay from save 029 parked and restored the flags correctly.
- **Title screen and demo:** left the flag at 00 and party size at 1.
- **Hidden menu code:** in the X menu press Down, Up, Right, Left, Select, Start, Select, Start, B. REAL, HUMAN, 6 of 6 from saves 002, 011, 029 and 050. It replays the menu tutorial. It is already public (SuperCheats lists it for the Japanese version). Random buttons during and after it (28,063 frames) never showed Swap.
- **Battle debug menu:** the check at C1:06A3 reads fixed ROM bytes that are not zero, so it needs a cheat code. Not usable on a plain cartridge.

## Not tested yet, best first
1. **Anything that writes 7F:5000-76EF while the flags are parked.** Boss fights, the FF:A000 module (probably the mine cart), other minigames, a proper decode of animation script commands 22 and 23 (C2:29A6, no range check seen), and bank C2 writes that spill from 7E into 7F. 7F:5000 also holds the room number table, so a hit there could matter too.
2. **Modules that run without parking the flags:** C2:0000 (called from C0:72DC and C3:489A) and C2:0003 (called from C3:4877 and C3:7B57). When they run, and whether flags are reloaded after, was not traced.
3. **Room number table changing inside a menu.** In a random run from save 028, 195 bytes at 7E:3400-356E changed while the menu module was active. Opening and closing the menu normally from saves 005, 011 and 028 changed nothing in the menu, and 011 and 028 were clean after closing. What caused the change, and whether it is put back, is unknown.
4. **The hidden menu code as an input injector:** tutorial state carried into the item, equip or save screens. Some item bytes changed on save 029, most likely items being used, not traced.
5. **Skipping Geno** (Bowyer trigger, on hold): Bowser would then unlock Swap with 3 members.
6. **Old DEAD entries that rest on an assumption.** Not started.

## In short (as written for the log)
- **Swap without a Reset (JP 1.0): not found** in the code of banks C0-C4 and C9, menu entries, event scripts and ordinary fights. Open: boss fights, minigames, C2:0000 and C2:0003.
  See glitch-research/swap-no-reset-2026-12-25/NOTES.md for limits and ranked routes.
- **Parked story flags (JP 1.0), FORCED, TOOL-ONLY:** during a fight the flags sit at 7F:6000-743F, Swap at 7F:7062 bit 2. Setting it carries over after the fight, 5 of 5 states; Game Over undoes it.
  No natural write found in about 221,000 frames of ordinary fights.
- **Hidden menu code (JP 1.0), REAL, HUMAN, already public:** X menu, Down, Up, Right, Left, Select, Start, Select, Start, B replays the menu tutorial. 6 of 6 from saves 002, 011, 029, 050.
  No use for Swap found in 28,063 frames of random buttons.
- **Peach joins twice at Marrymore (JP 1.0), FORCED, weak DEAD:** event 668 has no permanent flag, but nothing in L154 restarts it once the scene is over.
  437 positions and 3,328 moves tried, no positive control.

## Scripts
`smrpg-hunt-noreset\scripts`: `park.py`, `park2.py`, `park3.py` (forced flag), `bak.py`, `anitrace.py` (what fights change), `rd2.py` (code map), `code.py` (hidden code), `wed2.py` (Marrymore), `tabwatch.py`, `tabback.py` (room table).

---

# Part 2 (Dec 25, 2026, JP 1.0): the hidden menu code, and three old dead ends rechecked

Routes 1 to 3 of the list above were followed up in `glitch-research/swap-parked-flags-2026-12-25/NOTES.md`. That file also corrects two points here: C2:29A6 does check ranges for banks 40 and 7E, and the 195 changed bytes at 7E:3400 were the World Map, put back on leaving.

**Answer:** neither route opens Swap. Route 4 is closed. The three old DEAD entries hold, now with a test or exact numbers behind them.

## Route 4: the hidden menu code as an input injector. DEAD (code + tests)
- **It does play back stored button presses.** The player is at C3:736F and its scripts are at the pointers in C3:DDFA. The code starts script 3, which holds two presses only: A with the cursor put on row 1 (Equip), then B to come back.
- **Your own buttons are blocked while it runs.** Each frame it copies your press to $16 (used only to advance the text) and clears $10, $14 and $18 (C3:73A5).
- **It cannot reach another screen.** The player is called from 5 loops only: main menu, status, items, equip and Swap. Equip is always row 1, because the first six list entries are a fixed copy (C3:1749).
- **It leaves nothing active.** Every opening of the X menu clears its on switch $09AA (C3:156F). The star piece scene shares that memory, but no menu that runs the player can open without that clear or a fresh start.
- **One leftover:** $59 stays at 3. The World Map opened from the X menu behaved the same with and without it (saves 11 and 29, same variables and moves). The other menus that read $59 get it from the script command that opens them.
- **Item bytes on save 029:** opening the Items screen sorts the item list. It also happens without the code, and the items are the same before and after.

## Three old DEAD entries rechecked
1. **"Every opening refills the main menu list" (log line 144).** Not quite true: coming back from the World Map (C3:8FDA) and Beetle Mania (C3:D6D4) skips the refill. Still DEAD: the World Map code has no direct write to the list or cursor, and Beetle Mania (FORCED flag) left list and cursor alone in 8 long runs and about 5,000 other samples. 7 of the 8 runs went back out to the field.
2. **"Set flag by number cannot give 274" (lines 142 and 261).** Holds. Exact numbers for all 7 scripts: 1553 gives 34 to 36, 3074 gives 288 to 291, 3085 gives 296 and up, 3210 gives 1 to 256, 3348 gives 511 to 518, 3369 gives 4 to 259, 3375 gives 24 to 29. Swap needs 274.
3. **"A party reset always clears the Swap flag" (line 333), code only until now.** Holds in a FORCED test: a fight lost with "never saved" set and the Swap flag on, then title and New Game. The flag was 00 and Mario was alone. One run.

## New idea, not tested, low odds
- **Wrong item from the full-bag window (IDEA).** The window that opens when the bag is full reads the new item's id from $59 (C3:512E). The script stores it there a moment earlier (C0:C5AC) and the window opens later (C0:3DA1). If something else writes $59 in between, a different item would be offered. The gap looks like 0 or 1 frames, and the X menu is already blocked there. No use for Swap.

## Routes left
1. Skipping Geno (Bowyer trigger, on hold).
2. Endings of the 61 long fights and the end of the mine cart ride (see the parked flags notes).

## In short (as written for the log)
- **Hidden menu code as an input injector (JP 1.0): DEAD** (code + tests). It plays only A and B, main menu to Equip and back, blocks your buttons while it runs, and is cleared at every menu opening.
  Correction to line 144: returning from the World Map or Beetle Mania skips the list refill, but neither changed the list or cursor (Beetle Mania FORCED).
- **Set flag by number, exact values (JP 1.0): DEAD.** 1553: 34-36, 3074: 288-291, 3085: 296 and up, 3210: 1-256, 3348: 511-518, 3369: 4-259, 3375: 24-29. Swap is 274.
  Game Over with no save, then New Game, clears the Swap flag (FORCED, one run).

Scripts added: `tutdec.py`, `lst.py`, `item29.py`, `sort29.py`, `map59.py`, `mapbm.py`, `beetle.py`, `beetle2.py`, `govr.py`.
