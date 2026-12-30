# Party of 9: predictions and save pairs (written 3:13 AM Dec 25 2026, before any emulator run)

Offline only: a Python copy of the EXP code (expmodel.py), run on bytes from saved states. JP 1.0 and US give the same answers.
Control: normal party of save 020, 50 EXP: Mario 185 to 235 EXP and level 5 to 6, as the EXP table says.
Not modelled: the level-up screen that follows. It adds stats at offset +1 to +9 and moves at +10 to +13 for every entry that "levelled".

## What should change in 7F:F800-F8FF after one normal win
| Party (ids) | Prediction |
|---|---|
| 0 4 4 | EXP only, Mallow gets it twice |
| 6: 0 4 3 2 1 4; 7: +3; 8: +2 | EXP only, listed twice = paid twice. Nothing in gear, items or coins |
| 9: 0 4 3 2 1 4 3 2 1 (Peach 9th) | nobody gains EXP; loop count 20; entries 13 and 14 are the fight's frame counter ($3040 low, $3041 high) |
| 9th = Mario (0) | loop count 0: only Mario gets EXP |
| 9th = Bowser, Geno, Mallow | loop count 40, 60, 80; same frame counter effect, more junk entries |

Peach 9th, by fight length (high byte of $3040, 256 frames = 4.3 seconds each), bytes at F800 + offset:
| Length | Offset | Save 012 | Save 020 | Save 050 |
|---|---|---|---|---|
| 0 to 21 s | 00-50 | none | none | none |
| 21.3 to 25.6 s | 64 = gear slot 1 | none while gear slots 11 and 12 are empty | none | none |
| 25.6 to 29.9 s | 01 = Mario HP | 23 > 26 | 28 > 2C | none |
| 42.7 to 46.9 s | 10 = Mario's first move byte | 03 > 18 | 03 > 18 | none |
A byte goes up by 1 until the EXP table value for that "level" passes the word 10 bytes further on. Words of 9999 or more are skipped, so most item slots are safe. The low byte ($3040) can add one more change, but only on exact frames (table in sweep.py).
Save 002 (moves 01, Peach's word small): also Mario+2 00 > 1D at low byte 07.

Wrong if: a win at 9 with Peach last changes nothing at 42.7 to 46.9 s in saves 012 and 020, or everyone gains normal EXP, or it hangs first.

## Save pairs (calculated)
One byte is written every 2.49 us. The reset must come after file byte 3C7 (last party name) and before 430 (first story flag byte). At most 105 cuts, 262 us, about 1 try in 64 on the right frame.
1. Earliest: save just before and just after Mallow joins, at the same block (Mushroom Kingdom). Always usable: cuts 3C8-3D4, 13 cuts, 32 us, 1 in 513. If the script variables match too, up to 105 cuts. Saves at the same block in the practice set had 15 to 74 matching cuts in this stretch (37 to 185 us).
   Match needed: bytes 0 to 3C7 must add up to the same in both files. Joining adds 5 (size 1 to 2, name 0 to 4), so the rest must be 5 lower, for example 5 fewer coins with nothing else changed. After byte 3D4 the frame Mario hits the block can also make up the difference. No such pair is in the practice saves.
2. One reset for all: a 5-member file over a file from before Mallow joins. Example 020 over 001 (rooms 1ED and 031): cuts 3E8-3F2, 11 cuts, 27 us, 1 in 606 (room and position from the new file, story from the old). The sum is 4463 too low there. Selling the later file's items raises it by about 150 a slot, buying in the earlier file does the same.

## Resets needed to reach 9
- Repeating Mallow only: from 2 members, 4 resets give 6, then Geno 7, Bowser 8 and Peach 9 in normal play. 7 resets without any other join.
- 5-member file over a file from before Mallow: 1 reset, then normal play to Peach (6, 7, 8, 9).
- 5-member file over a file from before Bowser: 2 resets, each adds Bowser and Peach (5, 7, 9).
Peach joins last in all three, so she is 9th without the swap screen. A save keeps the size but only 5 names, so 6 to 9 may come back as Mario after a power-on. The swap screen can then put someone else 9th (not run).
