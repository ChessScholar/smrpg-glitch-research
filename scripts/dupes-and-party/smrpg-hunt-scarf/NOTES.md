# Attack Scarf on someone other than Mario (JP 1.0), Dec 26 2026

Answer: yes, on Bowser. TOOL-ONLY so far (Snes9x, mid-frame Reset placed by script). Needs two cut saves and the endless Swap cursor.

## Why it works (code + test)
- Who can wear an item is byte 2 of the item record (FA:014D + 18 x id), read only by the Equip menu (C3:1D5E, 249B, 2595). Not on load, not in fights.
- Equip menu: with fewer than 30 pieces in the bag the check is skipped when placing (C3:1C0E), the item lands, and in the same frame C3:2465 throws illegal items on the 3 visible members back into the bag. Buttons are off while an item flies ($0964). So no timing trick. Opening the menu and touching nothing leaves a wrong item on.
- Gear bytes are only written by: menu close (C3:72CF), fight end (C2:927C), load (C3:4D14), Game Over (C3:7AF7), script command 54 (C0:C326; only ever used on Mario, items 59 and 5C). All go by member number or keep every byte in place.
- Swap spot 142 = 7F:4180-41FF. Going from the world map into a room writes 02 02 55 02 02 02 55 02 02 at its start. 240 of 508 rooms (forced loads) leave the rest alone. Byte 1 is the member number, so a Mario block parked there becomes a Bowser block with Mario's level, stats, moves and gear. Closing the menu writes it to Bowser.

## Card
Slot 1: smrpg-calculator/bz/img/hit_1.bin (party Mario, Mallow, Geno, Swap on, Bowser not joined). Same bytes as the files its random-timing Reset script dumped as hits (runreset.sh, preset 015 alone, BizHawk).
Slot 2: preset 031.

## Steps (run/py/full.py, buttons only, one Reset)
1. Load slot 1. X, アイテム: throw away 61, 63, 66 x3, 67 x3, 69, 6B, 75 (one of two), 81. Keep 6F and one 75. Save over slot 1 at the inn block (sum of bytes 0-CE = 22387).
2. Reset. Load slot 2. X, そうび: scarf on Mario. Hold Up to the save menu (sum 22387 too). Slot 1, Up, A, Reset. Cuts CD-3C0 load (756 stopping points, about 2 ms). Runs used instruction 9500, 9700, 10050 in Snes9x.
3. Load slot 1: LV 13, 3 stars, Moleville inn, Mario + Mallow + Geno, scarf on Mario, Swap on.
4. Out to the world map, back into Moleville (06C).
5. X, いれかえ: Right, Down x141, Left, A, Right, Down x112, A, B, B. Mario's block is now at 142. Party unchanged.
6. World map, back into Moleville. Repeat step 5 exactly. Bowser now has Mario's block, scarf included. Mario keeps his.
7. To have Bowser in the party at once: X, いれかえ, Down, A, Right, Down x212, A, B, B (Geno out, Bowser in; Peach's stats become junk).
8. Walked into the inn, saved, Reset, loaded: still there (py/sv.py, once).

## Results
- Steps 1-7: 3 of 3 from power-on (seeds 1, 2, 3; out/full_1-3.txt, button lists run/out/rows_N.pkl).
- FORCED: scarf byte on Bowser in a fight (state 025): first hit 70 instead of 40, and he moves first. Scarf on Geno in preset 030 with the sum fixed: loads, and opening Equip leaves it on.
- Not tested: console, a full run with the first Reset in the same emulator, a fight after the real route, Bowser joining in the normal scene afterwards, a separate check.
- IDEA: the same two swaps copy all of Mario's gear, so taking it off Bowser should give second copies.
- IDEA: after a fight with 3 Mad Mallets, spot 5 is member number 3 (Geno) with 5C (Troopa Pin) in the accessory byte.

## In short (as written for the log)
- REAL, TOOL-ONLY so far (JP 1.0, Snes9x, 3 of 3 from power-on with one real mid-frame Reset, start file from an earlier real Reset; no disproof yet): Attack Scarf on Bowser. Party of 3 with Swap: swap spot 142 with spot 0 (Right, Down x141, Left, A, Right, Down x112, A, B, B), go to the world map and back into Moleville (06C), same swap again. Bowser gets Mario's level, stats, moves and gear, Mario keeps his. Going from the map into 240 of 508 rooms rewrites the member number at 7F:4181 to 2. Survived a save and load.
  Start: smrpg-calculator hit_1.bin with 12 items thrown away in slot 1, preset 031 with the scarf on Mario saved over it, Reset at a cut from CD to 3C0 (about 2 ms). Inputs, scripts: smrpg-hunt-scarf (NOTES.md, run/py/full.py).
- DEAD (code, plus one test of the bounce; JP 1.0): scarf on someone else through the Equip menu, a cut save alone, a second Mario, Game Over or a script. The Equip menu takes it off in the frame it lands, with buttons off; the rest keep gear bytes at their own member number. Reopen if something else writes 7F:F822, F836, F84A or F85E.
  Wearing it works: no check on load or in fights (FORCED, Geno and Bowser).
