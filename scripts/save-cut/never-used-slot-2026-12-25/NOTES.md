# Swap screen from a never-used save slot (JP 1.0, Dec 25 2026)

BizHawk 2.11.1, SubBSNES core, private copy `smrpg-hunt-ffslot`, rewind off, 1 emulator. US not tested, expected similar.

## Why it works
A reset partway through a save leaves new bytes up to a cut and the slot's old bytes after it. A slot nobody ever saved to holds FF in every byte. So everything after the cut reads as "flag on", the Swap command (save byte 452, bit 2) included. The game loads it if the sum matches.

## Requirement
The slot must be full of FF. That is a condition of the save memory, not a button input.
- **Flash cart:** yes. Slots 2-4 of all 55 preset files are FF. The sd2snes firmware also fills save memory with FF before it loads a file (`src/memory.c`, `sram_memset(..., has_gsu ? 0x00 : 0xFF)`, master branch, read online; which firmware ChessScholar's cart runs was not checked).
- **Original cartridge:** unknown. Needs a dump of a slot that was never saved to. 00, AA and 60 can't work (no Swap bit). 55 has the bit but needs another sum. Random bytes would need a dump first.
- **Emulators:** BizHawk's bsnes core starts at FF. The Snes9x build used here starts at 60 (no).
- A finished save into the slot uses it up for good. A reset that is too early leaves it usable.

## Recipe A: Mario alone (preset 001, Mushroom Kingdom inn)
1. Load slot 1. Shop next door: buy rows 3, 4 and 5 of the list, once each (21 to 3 coins). Back to the inn block, save in slot 1.
2. Power off and on, load slot 1, wait 34 frames, hop on the block, Right (slot 2), A. Reset at instruction 9060 of the 2nd frame. Or wait 16 and 9067.
3. File select: slot 2 shows LV 1, a star and an odd number, and no place name. Load it, X, Swap.
4. Factory: leave the inn and the town, map Up, Left, Up, A, Up, Up, A. That is room 350, then Up-Right on foot into room 220.
Runs: `m1.lua`-`m3.lua` (Swap), `f1.lua`-`f3.lua` (Factory), log `factory_runs_log.txt`.

## Recipe B: Mario and Mallow (preset 009, Rose Town inn 2F)
1. Load slot 1. Item shop, pink shopkeeper on the right, buy row 2 once (id 28, 17 to 3 coins). Back to the inn block, save in slot 1.
2. Power off and on, load slot 1, wait 72, hop, Right, A, reset at instruction 9061. Or wait 8 and 9046. Cut 44C, byte 3D4 = 86.
3. Load slot 2, X, Swap, A on Mario, Right, Down x173, A, B, B: items 11-30 become 19 08 20 08 23 08 24 08 27 08 2A 08 2B 08 33 08 3D 08 43 08, and both members are Mario.
Runs: `g1.lua`-`g3.lua`, log `mallow_runs_log.txt`.  Down x172 (run g3) writes gear FD 06 04 07 0B 07 0E 07 11 07 and items 16 07 25 07 2D 07 37 07 3D 07 instead.

## Window
One instruction, about 2.5 microseconds (calculated from one byte per instruction). The jump timing matters: 2 of 64 waits fit for 001, 2 of 80 for 009. `pick2.py` finds purchases from real save bytes, `window2.py` shows the needed sum for every cut.

## Limits
- The FF part turns on the star flag 7076.0 too, so save blocks refuse (found in the separate check). The slot survives power off.
- Not tested: fights with this file, finishing the Factory, a console.

## Mistakes worth knowing
- Preset bytes are not what a fresh save writes. Four camera-like bytes, 40A and 497 change on every real save, so plan with saves made by the emulator.
- `run.sh` once left an exit command behind and the next emulator closed itself. `start` now deletes it.
