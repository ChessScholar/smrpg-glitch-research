# store7f: can an indexed store reach the parked story flags? (JP 1.0, code reading only, no emulator)

**Answer: no lead.** No store in C9:59B3-6FC9 can reach Swap's byte while it matters. In the C0 / C1 / C2 / FF stores listed below, exactly ONE writes Swap's byte: the new game fill C2:98F3 puts FF over the whole save image, so 7F:FC52 = FF. It is never loaded (section 4a). For the rest, no index that the code or the game's own data can give gets there.

Targets: 7F:7000-70FF (parked flags, Swap = 7F:7062 bit 2), 7F:F800-FFFF (save image, Swap byte = 7F:FC52), 40:3000-30FF by bank window (80:7062 or 00:7062 = 40:3062).

What would have proved this wrong: one store that runs between C0:094F (park) and C0:0997 (put back) with an unbounded index and a base that reaches 7F:7062, or a field store that reaches 7F:FC52 or 40:3062.

## Rules used
- With a 16-bit X or Y, an index carries into the next bank. A 7E base B reaches 7F:7062 only if B >= 7E:7063. A 7F base only goes up, so F8xx stores can't go back to 7000.
- The parked copy only matters during a fight or the FF:A000 / C2:0012 modules (C0:0772-0785, 07C8-07D5, 07F5). Before each one, C0:0950-095B rewrites all of 7F:6000-743F. So a FIELD store into 7F:7000-70FF does nothing.
- During a fight, live 40:3062 is thrown away (C0:099A-09A3 copies 7F:6000 back). So fight stores through bank 00 or bank 40 do nothing to the flags.
- The second processor can't write work RAM (7E / 7F).

## 1. C9:59B3-6FC9: 151 indexed stores and 1 block move, all FIELD only
Callers: C0:062E -> C9:5815, C0:0621 -> 63E6, C0:323B -> 5B39 (room draw), C0:042C -> 6C6F (room load), C0:0738 -> 6FB7. No C9 call in the fight path C0:0772-0785.

| Code | What | Index | Reach |
|---|---|---|---|
| 59BD-5A6F | hit block tiles (from 5815) | 2*(row*width+column), row is 8-bit (5871), 8x8 multiply (585B, 588E) | by code up to about 7F:8502, so it does cover 7F:7000-70FF, but only in the field where that copy is dead. A below-zero index lands at 7F:FE80 up to 80:0182, above FC52. Real data: 7F:019A-1EB3 (122 rooms, 1,102 cells) |
| 5B34 | tile build | limit CPX #$2122 (5AE6) | 7F:B000-D122 |
| 5BF6-61A8 | room picture | fixed loops | 7E:C000-DFFF |
| 64BD-6B67 | six scroll strips | X starts at a constant (6486, 65B7, 66E8, 681D, 695A, 6A97), counter $70 is 0Eh or 10h | 7F:7400-757F. Lowest byte is 7400, above 70FF |
| 6C7F-6C8E | clear cell marks | constant loop | 7F:D200-E290 |
| 6CA9 | block move | constant | 7F:E300-F390 |
| 6D44-6D5A, 6EBF-6ED6 | exit / trigger list F400+6n | count of cells | highest 7F:F513 (room 41, 46 cells) |
| 6D6B-6D91, 6EE7-6F11 | cell marks D200+X, E300+X | cell number, NO limit check in the code | F800 needs X >= 1500h, 80:7000 needs X >= 8D00h. Highest in rooms 0-509: 103Ch (room 361) -> 7F:F33C |
| 6FB7-706x | cell lookup for the scripts | none | no store into 7F |

## 2. Other field stores
- C9:7533-7994: X is always a constant 7E00-7E70 (7526-7748) -> 7F:7E00-7E82. C9:E487 / E4E7: X = 7E20-7E50 (E44B-E483).
- C9:534E 7E:8800-8C1F. C9:5295 7E:8000 + 7 * 8-bit count (5282). C9:E0DD up to 7E:D6FF. C9:E3C8 up to 7E:BFFF. C9:E94D 7E:DBE0-DE9F.
- C0:C31F / C346 / C39A bag slots: loop counts 1Eh and 0Fh -> F864-F8BD.
- C0:C35D equip (F80C + id*14h + type), C0:C531 HP down and C0:C4FF HP refill (F801 + id*14h): Every id 0-255 was tried. None hits 7F:FC52 and none reaches 80:7062 (top is 80:0BFC).
- C0:B8B6 only fills fixed thread slots 6F58-6FE8 (B909-B92C).
- C0:AADB / AAE5 sprite copy: target bank is 40 (AAE1, AAEB), not 7F.
- Unpacker C0:F7AC writes 0000-0008,X. In bank 7E it can't pass 7F:0008. Room blocks stay in 40:4000-60C1 (store7f_sizes.py).

## 3. Fight menus, bank C1 (data bank 7E)
These bases are high enough to reach 7F:7062, but only with an index of F06Ah or more:
- 606B, 608F, 60C2, 610C (7150 / 7550,Y): constant starts and counts (6039-60D2). 6128 (7EF8,X): X stops at E0h (612C).
- 65D0-65E3 item list: X stops at 1Eh (65E8), Y never passes X. 6651-66E2 move list: 4 bytes * 8 bits (663C, 6645) -> Y <= 20h.
- 6961-6A2E: Y from $8C = 0, 2A0h, 540h (68D4-68F3) plus 14 rows. 6A72-6AB3: X <= A8h. 6B87 (70C3,Y): 11 letters, Y <= about BBh.
- 7003 (7FF8,X): X starts at 10Ch or 16Eh (6F80, 6F87), 6 * 12 words.
- 7000,Y / 7000,X stores (5CB9, 5D17, 5D9B, 2D7E, 39EA) top out at 7F:6FFF whatever the index.
- Unpack calls 22ED and 7AAE go to 7E:7000 (22EF, 7AB8), same 7F:0008 ceiling.

## 4. Fight code, bank C2
- The 25 "7F:F8xx + index" stores that NOTES-parked-flags left open are now traced. They only go up, so never 7F:7000. FC52 needs an index of 3xxh-452h, 80:7062 needs 7858h.
  - 9268, 9935: 0-0Eh. 98F3: 0-7FEh = the whole image, see 4a. AECC, AEDE: 0-1Ch.
  - BC10, BC31, BC52, BC73, BC94, BCB5: slot loop stops at 1Eh. BE14: X = $072C, the used item's slot (0-1Dh per fightout.md, not reread).
  - DD49, DD61, DF8A, DF8E, DFC7, DFF1, E01D, E047, E4AD, E4B7, E4BB, E4C4: X = $0820 list = C2:DD77 table (00 14 28 3C 50 for ids 0-4). E0D3: same plus move number / 8.
  - The list slot 400062,X counts 0 up to $0830 (DE0D, E53C-E544). A party of more than 5 was not checked here (needs a broken file).
- C2:A01E is the one path that uses these stores WITHOUT parking (C0:07D8, 07E2), so 40:3062 is live there. The index is still 00-50h. DEAD.
- 7E:E000,X monster variables (A529, A57E, A5B7): one byte, 0-FFh. AEC5, 9BE0, 9BF8, 912B: fixed loops.
- Pointer stores: 52A8-52FE and 61BA-61BF go to 00:3200-32E0 + Y (palettes, bank 00). 7F23 goes to 40:5000 + $BA (7E8D-7E95). 870A-885D use data bank 40 (86DD). None is bank 7F.
- D8EA-D971 belong to a second-processor routine (D71C, set at A1C0 as $306E). A87E is a data table, not code.
- Raw byte search of C2 for 9F xx xx 7F, 8F xx xx 7F and 54 / 44 7F xx agrees with the code map: no extra store. Fixed ones: 7040, F8AF, F8B1. Moves: 92BF, 99C9.

## 4a. The one store that does hit Swap's byte: new game fill C2:98F3
- Runs from C2:0000 (C3:489A new game, C0:72DC title demo). The image then holds FF, Swap bit on, until the first save. snapshot.md line 21 already knew this. The way out, read again:
- The image goes to the live flags only at C0:0D34-0D3D, reached only when $5F is not 0 (C0:02D2, 02DC).
- $5F is set in two places only (byte search of C0, C2, C3, C9, FF). File select C3:4F12, after the full 800h copy 4CFD-4D1A came back good (4F0A). Game Over C3:7B5B, after the full copy 7B08. New game and an empty or bad last slot leave it 0 (4EFB, 7AD5, 7ADE, 7AF2).
- The fill itself runs only on the $5F = 0 branch (C3:486D-489A). The first save rewrites the block from the live flags (C0:0C1A-0C23).
- So dying before the first save goes back to file select, it does not load the FF image. DEAD.

## 5. CORRECTION: animation script commands 22 and 23
- scripts/anim7f.py searched for the wrong command numbers. It guessed the table at C2:0D45 and looked for 18 / 19. The real dispatch is JMP ($0D31,X) at C2:0C50, so the storing commands are 22 (2B47) and 23 (2B70).
- Redone two ways. store7f_anim.py, byte search with 22 / 23: in banks C2, F5, FA nothing aims at 7F:7000-70FF or F800-FFFF. fightout_mem.py, a walk of the scripts that already uses the right table: only ONE store goes to bank 7F, to 7F:0021 at F5:1A0F.
- The old conclusion stands, now on a correct test. Script addresses are fixed numbers (C2:2A3F), no index.

## 6. Mine cart / credits, bank FF
- Unpacker FF:A57A (stores A5CB, A61A): 6 calls, all to 7E. All six were unpacked and each size matches its header. Highest byte 7E:BEFF (store7f_credits.py).
- ABC9: 7E:7000-77FF and 7E:8000-87FF (AAF1, AB08). B67A / B690: 7E:E500-E7FF.

## 7. Fight interrupt handlers ($306E, $3070, $3072, $3076)
- $3070 (main processor): 8F68, 9C9D, FF:A899, all in the code map. $3072: 906F and FF:A978 are a bare RTS, 9E69 only sets $3482.
- $3076 handlers read (9DC8, 9E7D, 9070, FF:A979) use $2301 / $220B, second-processor registers. $306E handlers: only D71C read, it sets $2225, also a second-processor register. The other $306E handlers (store7f_nmi.py lists them) were not read. They share the same entry (C2:06A3, FF:A52F), so they should be second-processor code too, which can't write 7F.

## Not covered
- Rooms 510 and 511 in the cell and hit block checks. Hit block check: tile changes were not applied and memory past 7F:3FFF was not modelled.
- Code map iram_scpu.pk is partly guessed at jump tables, so a C1 store it never reached could be missing. C2 has the raw byte search as a second check, C1 only for bank 7F stores.
- Menu bank C3 stores (only the $5F path in 4a was read). C3:7B2D copies member bytes into the image with ids from the slot; only id 55 would touch FC52, which needs a broken file. Live popup counts and the draw list at 40:3D00 (tables.md).
- C9:7055 counts down from $0240. If a lookup could be asked for in a room with 0 cells it would loop 65,536 times. Not followed: it stores nothing into 7F.
- Nothing here was run in an emulator.

Scripts: store7f_cells.py, _scan.py, _unpack.py, _sizes.py, _hit.py, _top.py, _anim.py, _nmi.py, _credits.py
