# Parked story flags and Swap, notes (Dec 25, 2026, JP 1.0)

**Question:** can buttons alone change the copy of the story flags that is parked during a fight or minigame, so that Swap (いれかえ) is on afterwards without Bowser and without a Reset during a save?

**Answer:** not found in the places below. No code was found that can reach the parked Swap bit (7F:7062 bit 2), and no fight changed it. Two of the three open routes are closed. All tests used Snes9x and save states. Every fight and scene here was FORCED (script edited in emulator memory, party of 5 with raised stats).

## Route 1: writes to the parked block 7F:5000-76EF
- **All 256 enemy packs, bosses included, once each:** 409,542 frames with random attacks, specials and items. Only `$7040` (the fight result) changed. 195 fights ended, 61 were still running at 2,600 frames.
- **Those 61 again with weaker attacks and other backgrounds:** 92,748 frames, no change. None of them ended here either, so their endings were not seen.
- **End of fight:** in 71 fights that ended, flags `$7041-$709F` afterwards matched the parked copy from the start of the fight. Positive control: setting the bit by hand was reported, and `$7062` came back as 05 instead of 01.
- **Normal, not a lead:** 1 or 2 frames after the flags are copied back, the room reload reuses 7F:5000-6E5D.
- **Animation commands 22 and 23:** correction to the last notes. C2:29A6 does check ranges for banks 40 and 7E. It has no check for bank 7F, but there the address is a fixed number in the script with no index added (C2:2A3F). A byte search of banks C2, F5 and FA found no believable command aimed at 7F:5000-76EF. This was a byte search, not a full decode.
- **Battle code (bank C2):** the only direct writes to 7F:70xx are 8 places, all `$7040`. The other direct bank 7F writes go to 7F:F8xx. No write that could spill from 7E up to 7F:7062 was found; that would need an index of about $8800 or more. Bank C1 has 2 byte matches (7F:8Fxx, 7F:FFxx), neither in the block.
- **Mine cart (FF:A000):** no direct write to bank 7F found in FF:A000-FFFF. Two forced runs of about 8,700 frames each changed nothing in the block. The screen was black at the end and the game had not returned to the field, so the end of the ride is not covered.
- **Star level-up:** not rerun. It uses the same bank C2 code listed above.

## Route 2: C2 entries that skip parking
- **C2:0003** (from C3:4877 and C3:7B57) is an empty stub. DEAD by code.
- **C2:0000** (from C0:72DC and C3:489A) is the new game setup: it fills 7F:F800-FFFF and starting stats. No write to 40:3062 seen in the part read (C2:98ED, start of C1:012A). DEAD by code, C1:0161 not read to the end.
- **C2:A01E** also runs without parking (C0:07D8, C0:07E2). Forced script commands `4E 00-10`, `4F 00-09` and `FD 4D 01-07`, 1,500 frames each: no flag in `$7040-$709F` was different at the end. Weak: several showed no visible module change, so they may not have run in full.

## Route 3: the 195 changed bytes at 7E:3400-356E
- Replayed exactly (seed 77, save 028). Cause: the **World Map opened from the X menu** uses that memory as work space.
- The parked copy at 7F:5400 stayed equal to the old table. After leaving the map and menu, 0 bytes were different. Closed, no use.
- 160 other random menu runs (saves 005, 011, 028, 050): no change.

## Not covered
1. Endings of the 61 long fights, and every formation inside each pack (a pack picks one at random).
2. The end of the mine cart ride.
3. IDEA, low odds: 25 byte matches for bank C2 writes at 7F:F8xx plus an index. The index sources were not traced. An index of $800 or more would land in low memory, not on the flags.

The better use of time is the older routes: the hidden menu code as an input injector, skipping Geno, and old DEAD entries that rest on an assumption.
