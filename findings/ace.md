# Running our own code (ACE)

## Running our own code (Dec 25 2026). JP 1.0, Snes9x. PARKED, nothing REAL. Files: smrpg-hunt-ace (NOTES-4.md is the newest, NOTES.md, NOTES-2.md, NOTES-3.md, scripts)
- FORCED (run twice, both controls normal): a swap with spot 236 puts id 66 and a jump on a party slot, closing the menu rewrites the jump at 7E:0008, and code in the item bag runs. The bytes were planted in the spot itself (7F:7081 and 7F:70A0-70A3), the program and the swap flag were planted too. scripts/t3.py, preset JP_015.
  Correction: this entry used to call those bytes story flags $7081 and $70A0. The X menu never copies story flags there. No buttons-only source for the bytes found: in 510 forced-load rooms 32 spots have id 66, none with a jump.
- DEAD (code + test, presets 15 and 9): setting spot 235 or 236 through script memory or story flags. While the X menu is open those spots hold screen graphics. Only C0:094F copies script memory there, and after a battle it is overwritten before the field returns (3 of 3).
  Not tested: the X menu after the other two callers of that copy (C0:07CB, C0:07FB). On the world map X does nothing. NOTES-4.md, replan/scripts/t67.py, s235.py, bt.py.
- NOT FOUND in 13 walked places (all 256 swap spots): id 66 or 67 at byte 1 of a spot. The stack (7E:1FF1-1FFA) is out of write-back reach. scripts/reach_blocks.py, out/walkdumps.pkl.
  Not searched: the debug room, places outside those 13, battle blocks changing mid-fight.
- DEAD (play from save 015 with the swap flag poked, + code): the paper route of 6 swaps + 6 events that set story flags $7081 and $70A0-$70A3. The table reloads when you enter a place from the world map (4 of 4), the waterfall room (045) has no X menu (165 tries), and 4 of the events never run the lines that were counted.
  With swap and event joined by doors, $7081 = 66 stays 2 bits short (120 rooms, 27 events, before Bowser). It would not help anyway, see the spot 235 and 236 entry above.
