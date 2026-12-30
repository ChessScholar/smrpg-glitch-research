# Reset during a save: result (Dec 24 2026)

**Label: IDEA, not ruled out.** Code read on JP 1.0 and US, plus offline tests on copies of save files. No emulator run, no real save written.

## In short (as written for the log)
- IDEA (JP + US code, offline files; TOOL-ONLY for now): reset while saving an early file over a later one. The mixed file passes the game's checksum with 1-3 members + the swap command. Best pair: 015 Boosters Pass (coins edited 823 to 992) over 016 Boosters Tower, any of 57 cuts 40B-443, 0.14 ms. The old file must already have Bowser. Next: boot mixed/B in a private emulator copy.
- IDEA, same trick, wider: cut anywhere from CF to 3C0 (754 cuts, 1.9 ms) keeps the new file's stats, items and coins with the old file's room, party and story, so rewards could be taken again. Files and scripts: glitch-research/save-reset-2026-12-24.

## Code (US address; JP = +64 hex for the copy, check and load routines, bytes otherwise the same)
- C3:4B70 sums 7FC bytes at 7F:F800, stores the inverse at 7F:FFFC, then C3:4BB2 copies 7FE bytes straight over the slot, low to high. One copy, no "unfinished" mark.
- Before it, C3:4CBE writes only 40:07FE (last slot), which is outside the sum. NMI is off (C3:4FE0) from the packing until the copy ends.
- Other writes to save memory found: boot clean-up, the bad-file mark (first byte = FF), the sound setting, the credits flag (C9:EDDD). Found by searching for the write-enable register $2226. Hits in banks C6 and up were taken as data, not checked one by one.
- Load: boot check C3:4C4A tests the sum only. Slot load C3:4C99 tests the first byte only. Unpack C0:0C4E copies room, size and all 5 members with no check, and only caps a battle-size copy at 3. C0:0D31 copies the flags back whole. No repair of the party or $7062.2 found in these routines. The entry events of the loaded room were not read.

## Save files (55 JP saves from one playthrough; 16 early x 39 with the command = 624 pairs)
- 13 pairs pass with nothing changed, but only at 1 or 2 cuts each.
- Typical pair: longest run of passing cuts is 10 (25 microseconds). Best: 57, 015 over 016, needs +169 in the sum. Coin counts 227, 482, 737 or 992 in the early file do it.
- The US preset saves are the same playthrough converted, so they are not a second sample. With one file name in every slot they give the same numbers.
- Bytes D0-3BF are the same in all 55 saves. That is why the item cut is so wide.
- mixed/A = 008 over 044, cut 41B, nothing edited, party of 2 + command. mixed/B = 015 over 016, cut 427, coins edited, party of 3 + command. JP and US each. Both pass a Python copy of the game's check.

## Timing (calculated, not measured)
52 master clocks a byte, about 2.5 microseconds with memory refresh. Whole copy 5.1 ms, after about 22 ms of summing.
| Window | Cuts | Time | Part of a frame |
|---|---|---|---|
| Best swap pair | 57 | 0.14 ms | 0.9% |
| Whole swap range | 139 | 0.35 ms | 2.1% |
| Items over old story | 754 | 1.9 ms | 11% |

A miss before the copy changes nothing. A miss after it finishes the save. Any other cut fails the sum and the slot shows empty. Keep a spare of the later file in another slot.

## What each cut gives (new file up to the cut, old file after it)
| Cut | New over old |
|---|---|
| 001-0B4 | part of the new stats, equipment, items; old everything else |
| 0CF-3C0 | new stats, items, coins, FP; old room, party, story |
| 3C8-452, early over late | early party, room, items; story flags early up to the cut, late after it; swap command kept |
| 3C8-452, late over early | late party, items, room; some late flags missing, so some events and rewards may come back |
| past 4F0 | almost all new; some later data old (use of 4F0-7FB not mapped here) |

## Limits
- Not a skip. The swap command comes only from event 1331, which adds Bowser. So the old file must come from after he joined: earlier in this run, or from an older playthrough left on the cartridge. Whether run rules allow the second was not checked.
- What it may be good for: the endless cursor with 3 or fewer members (memory corruption, FORCED earlier with $7062.2 poked).
- The sums must match exactly, and the game never shows them. A person needs a route worked out in advance. Whether every byte before the cut (position, counters) repeats from one save to the next was not checked.
- Only a real console can settle: whether reset damages the byte being written, how much the button's timing varies, and whether power-off behaves the same.

## Next, when emulators are allowed
1. Boot mixed/B, then mixed/A, in a private copy of the save data (JP, US). Open the swap screen with buttons.
2. If that works, reset partway through a frame in a core that allows it. Start with the item cut, the widest window.

# Follow-up: Bowser as third member (Dec 24 2026, offline)

**Yes on paper. Label: IDEA, TOOL-ONLY.** One playthrough, JP saves. US code is the same, and the converted US saves give the same numbers.

## In short (as written for the log)
- IDEA (offline, JP + US code): save 010 Bowyer (Mario + Mallow) over 012 Moleville Star with a reset at cut 416-432 (29 cuts, 0.07 ms) or 437-446 (16 more). The result passes the check with 2 members, $706E.4 and $7083.6 set, no Bowser yet. Test file: mixed/D.
- Needs in the early file one Honey Syrup gone and coins 80 to 139, and in the later file coins 644 to 768. The later file must be from after Bowyer, so not a skip. Next: boot mixed/D, walk to Moleville, see if Bowser joins 3rd at L202.

## Details
- $706E is byte 45E and $7083 is byte 473. Every cut from 3C8 to 45E keeps both from the later file. For cuts 416-430, everything from $7040 up is from the later file; only some of $7000-$7025 is early (values printed by bowyer_fix.py, uses not traced).
- Event 2448 (Geno joins, Bowyer) starts with "if $7083.6 is set, leave" (JP + US), so it should not run again.
- Other pairs: 009 over 012, 20 cuts 41F-432, needs only coins (17 to 0, and 644 to 697). 010 over 011, 43 cuts 40B-435, needs 16 of 17 bag items gone, so not practical.
- The coin and item changes were made by editing copies. Battles for coins also change EXP and HP, and using a syrup changes FP, so a real route must recount the sum. Selling the syrup avoids the FP change.
- Not checked: whether the path really opens, whether Bowser joins as third (code says yes, log "Bowser as 3rd member"), whether the early $7000-$7025 values matter.
- Scripts: bowyer.py (pairs), bowyer_fix.py (changes and mixed/D).

## Boot test of the mixed files (Dec 24 2026, 23:10 on)
**Label: FORCED (JP 1.0 + US).** The files were built by hand, not by a real reset. Headless Snes9x, 1 emulator, save data in memory only. One run each per ROM, same result on both.

Log entry:
- FORCED (JP + US): half-written save files load. mixed/A (2 members) and mixed/B (3) reach the field with the swap command in the menu; buttons only from there, the cursor ran 30 rows past the end and a swap changed the party. With one bit wrong the slot is marked empty and a new game starts.
- FORCED (JP + US): mixed/D (010 Bowyer over 012) loads as Mario + Mallow, Geno's scene stays off in L232, the far exit opens the world map, and Down, Left, A enters Pipe Vault (L55). With $706E.4 cleared the same buttons only reach Rose Town.

| File | Room | Party | $7062.2 | Result |
|---|---|---|---|---|
| A | 67 | Mario, Mallow | 1 | screen opens; swap with $3054 put a second Mario in Mallow's place |
| B | 337 | Mario, Mallow, Geno | 1 | screen opens; swap with $3055 put a second Mallow in Geno's place |
| D | 227 | Mario, Mallow | 0 | Geno's scene off, path to Pipe Vault open |

- After the swaps the menu closed and Mario could still walk.
- In the D test Mario was placed by edit at the L227 and L230 triggers and near the far exit of L232, and the maze counter $7045.4 was set by edit. Holding Up from the L232 entrance walked him past the trigger with the party still at 2. With $7083.6 and $706E.4 cleared, the scene started.
- Not done: walking from the save to L232 and on to the far exit with buttons (a short search did not find that walk), Pipe Vault to Moleville and Booster Tower, Bowser joining as third, and any real reset.
- Scripts and pictures: boot-test/. Run folder: smrpg-hunt-savereset.
