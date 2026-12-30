# Easier and earlier save-reset setups (Dec 25 2026)

BizHawk SubBSNES core, private copy, 1 emulator. Tries = 16.6 ms frame / window, for a person who hits the right frame but not the moment inside it. Times are calculated (52 clocks a byte plus refresh); the number of working cuts is measured.

| Setup | Needs a post-Bowser file | Working cuts | Time | Tries | Status |
|---|---|---|---|---|---|
| 008 over 044 (first find) | yes | 11 | 27 us | 606 | REAL, TOOL-ONLY |
| 015 over 016, both at the Moleville inn | yes, one made just after Bowser joins | 57 | 142 us | 117 | worked, buttons only, 3 of 3 from power-on on JP and US; needs a disproof check |
| Same pair, everything lined up | yes | 125 | 312 us | 53 | IDEA |
| Swap version, hard limit (party byte 3C7 to swap bit 452) | yes | about 139 | 347 us | 48 | calculation |
| 015 over 012: new levels, items, coins with the old story | NO | 769 | 1.9 ms | 9 | FORCED (JP + US, coins poked 823 to 861), first, middle and last cut loaded on each |

## In short (as written for the log)
- Pending disproof (JP 1.0 + US, TOOL-ONLY, no edits): save 015 over 016 at the Moleville inn block, reset at any of 57 cuts 40B-443 (142 us). Loads with Mario, Mallow, Geno and the Swap command; Down x172 then a swap adds items 19 08 20 08 23 08 24 08 27 08 2A 08 2B 08 33 08 3D 08 43. The old file is from right after Bowser joins.
- FORCED (JP + US, coins poked before saving): no post-Bowser file needed. Save 015 over 012 and reset at any of 769 cuts (1.9 ms): levels, items and coins of 015, story of 012. Any two saves should do this if the sums match, which coins can fix. Early misses leave the rest of the slot intact, so the old file needn't be restored after them.
- IDEA (code): the same reset between a save before and after Mallow joins keeps him in the party with his join event (331) not done yet. That event tests $7082.1 and not the party, so he could join twice. Repeats could push the party past 5. Not run.

## What limits the window
- A cut keeps working only while old and new bytes are equal, so use two saves from the SAME block with the same walk to it. Room, camera and most script bytes then match.
- In 015/016 the working stretch is split by script variables $7011-$7015 (bytes 401-405), which are left over from earlier scenes. Leaving and re-entering the room, or sleeping at the inn, does not change them. If they matched, 125 cuts would work.
- The swap version can never pass 139 or so: the party is at 3C2-3C7 and the swap bit at 452.
- The items version is wide because bytes CF-3CF were equal in both files. It ends before byte 3D4, so the save-block timing doesn't matter. Only the coin and item sum does.

## Inputs, 015 over 016 (pair2.lua)
Card: slot 1 = 016, slot 2 = 015, slot 3 = 016, bytes unchanged.
1. Load 016. Down 70 (leave the inn room), wait 120, Up until inside, wait 120, Up-Left until x = 48, wait 10.
2. Wait 8 (US 8 or 11), Up 10, wait 4, B 10, B+Up 9, wait 250. Save over slot 1.
3. Power on, load 015, same walk. Wait 27 (US 29 or 30), same jump, pick slot 1, Yes.
4. Hold A; on the 2nd frame reset at instruction 10148-10204 (JP), 9832-9888 or 9818-9874 (US).
5. Load slot 1. X, Swap, lowest member, A, Right, Down x172, A, B, B.
Byte 3D4 must be 92 higher (decimal) in the new file than in the old one: JP 4B and A7; US 46 and A2, or 4B and A7.
Controls: one instruction outside the window on either side gave an empty slot.

## Other answers
- Bank C3 has one save copy instruction and one caller, the save menu (both ROMs). Earlier notes found no other whole-file write and no backup copy. New Game was not tested here.
- A failed check only sets the slot's first byte to FF. A slot emptied that way kept every other byte through a boot (tested once, JP), so leftovers need not be a valid save. Saving over it again and hitting the window was not finished.

## Not run
The items version with buttons only, a second Mallow, box bits kept old with new progress, a real console.
