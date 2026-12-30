# Messing around with the Swap screen and broken save files (Dec 25 2026, JP 1.0)

Nothing here gets Swap without Bowser by hand any easier than the 015 alone corner routine.

"Loader" means: a saved emulator state on file select, slot 1 overwritten in memory, then A pressed. So everything marked FORCED was made by editing a file, never by a real Reset.

## In short (as written for the log)

- DEAD (JP 1.0, played, headless Snes9x): anything left over after a Reset. Memory a Reset keeps (7E:1D00+, 7F, BW-RAM 40:2000+) filled with 00, FF or random bytes, then Reset, load, 60 random moves and the menu: identical play from 19 presets. New Game after a Reset: same.
  Only $7120-$71FF and object bits 678-69B keep the junk, and no script or object uses them. So a Reset outside the save copy leaves nothing behind. Script: junk.py, junknew.py.
- FORCED, TOOL-ONLY (JP 1.0, loader, Snes9x): split room number. The save keeps the room in two bytes, 3C0 low and 3C1 high. A Reset exactly between them (one byte, about 2.6 us) gives the new save's low byte and the old save's high byte, with the old file's party, story and position. 194 of 864 pairs of save rooms put Mario on a floor.
  Biggest jumps: Bean Valley 0FB over any 1xx save = Smithy's Factory 1FB, after Count Down (leaves to 1B2 or 0EF). Kero Sewers 03E over the Mushroom Kingdom inn 1E5 or 1ED = Land's End desert 13E, walks on into 13D. Rose Town inn 05F over 1xx = Culex's room, no way out found. Booster Tower 0C9 or 0C7 over 1xx = Bowser's Keep action rooms 1C9 and 1C7. The full list is in this folder.
  Not done: a real Reset. Real presets do not fit yet: 004 over 003 is 167 too low, 0-3C0, so items or coins have to change first. The swap based credits warp is already much stronger for a TAS.
- FORCED (JP 1.0, loader, preset 009): party size byte 3C2 from 0C to FF. X breaks the menu: 7E:000B goes to 00 and never comes back. 06 to 0B looked normal in a short script. Real saves hold only 1 to 5, so 0C and up would need a never-used slot. TOOL-ONLY at best.
- DEAD (JP 1.0, code): save menu cursor starting outside slots 1 to 4. Its limits test only for "equal" (C3:4E81, C3:4E8D), but 07FE of 4 or more is set back to FF (C3:4C99) and the cursor is zeroed (C3:7321) before every opening.
- DEAD (JP 1.0, code): a broken slot through Game Over + Continue (C3:7AD5 checks the sum first); leftover start mode $310B (both New Game paths write 0, load writes 1); endless Swap cursor from a stale party size (clamp at C3:632C, $0925 written on every opening).
- DEAD (JP 1.0, code): finished-game mark 40:0FFE (used once, event 2291, changes one map tile). Hidden "UNTITLED" Select branch on file select (C3:48A9) needs ROM word C0:7FAC = 0, and it is 0C01.
- NOT FOUND (JP 1.0, loader, Snes9x): the Swap bit $7062.2 turning on by itself without Bowser. Random moves, jumps, talking, fights and menus in 227 mixed files that start without the flag (cuts CF, 140, 200, 300, 3C0, 3C8, 3D8, 3F0, 442, 473, 4F0, 69C), 418,297 frames, about 2 hours of play, checked every frame. Not covered: long play in one file, and any scene the random moves did not start. Script: playmix.py.
- IDEA (JP 1.0, code): a hidden battle party of Mario, Peach and Mallow loads only when the pack number is FFFF (C2:9229-9259). Script battles take the pack from $700E, and nothing was found that writes FFFF there. Low payoff.

## Notes that are not finds

- During a battle the field's memory is stored at 7F:5000-743F and 7F:76B0 (C0:094F) and put back at C0:0997. The flags live at 7F:7000 then. Battle code touching it by a full address: only 7F:7040, the battle result. Writes through a pointer were not checked.
- File bytes: 3C0-3C1 room, 3C2 party size, 3C3-3C7 party, 3C8 goes to $3176 (cleared at a room change, not at a load), 3D0/3D2/3D4 Mario's position, 3F0-4EF story flags $7000-$70FF, 4F0-69B object bits, 69C-6DB box bits, 6DC-7FB unused.
- Hitting a save block always saves the same spot, whatever side Mario jumps from. That is why every split room was tested from the block's own spot.
- Room 0 is a leftover debug room (event 3090 lets anyone join and opens the save menu). No route to it.
- The only save menu without a jump is in Monstro Town (event 2078, room 144), after Bowser, so it does not help.

## Files

- scripts\matrix.py: every split room pair. scripts\sizes.py: every party size. scripts\playmix.py: random play in mixed files. scripts\junk.py: leftovers after a Reset.
- SPLIT_ROOMS.txt: the walkable pairs, with Mario's start spot.
- Private work folder: smrpg-hunt-mess
