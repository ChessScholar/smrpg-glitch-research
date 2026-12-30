# modules: menus and minigames writing where they should not (JP 1.0, code reading only)

Status: working notes, Dec 25 2026.

## Ideas listed before starting (cheap first)
1. Shop: quantity x price overflow, coin math, buying with a full bag, sold-out list shorter than cursor.
2. Full-bag window: cursor on row 30 or an empty row, wrong item id from $59.
3. Equip list: list gets shorter while the cursor or scroll stays past the end, so junk is read as an item and put on.
4. Items: item used on a member slot past the party size (cursor left from a 5 member party), item sort running past 30.
5. Name entry: 9th letter, delete at position 0, position left over.
6. File select: copy/erase with source = target, slot number 4, block move length.
7. World Map: node or path index past the table from a bad previous location; writes at node index.
8. Mine cart: track position / lane / score used as index, results $7030-$7033 with no cap.
9. Beetle Mania: score digits, shot slots, star slots, high score write.
10. Midas River / waterfall: player x or coin count as index.
11. Level-up bonus: member number, level, bonus choice as an index into party data (writes to 7F:F800+).
12. Star piece scene: star count from the script as an index.
13. Silly: hold a button through a module exit, so the next module starts with a stale $58/$59 or cursor.
14. Silly: second controller, soft reset combination inside a minigame.
15. Silly: pointer writes [dp],y or (dp),y with a data bank left on 40 or 00 (I-RAM $3032 party size at 00:3032!).

## Tools made
modules_lib.py (own code map), modules_c3map.py (bank C3 map, about 2x the old one, incl. second-CPU parts started through C3:0651), modules_show.py START-END, modules_stores.py, modules_sa1.py

## Closed so far (by reading)
- Shop buy/sell: cursor 0929 bounded by 0927 (3A25, 3A34, 3ACF); sold out list closes shop 3AD2; money check is signed 3A6B/3A6F; coin cap 3F3D; sell cursor 15 rows x 2 columns (3ED5, 3EE4, 3EF2, 3EFE); A blocked while the price is not refreshed (3A61, 3F23). Trash can A0 and empty FF can't be sold (3F2B, 3F2F).
- Name entry: letter place 0929 clamped 0..7 (43F6, 43C3), store 43EE and copy 4432 are 8 bytes fixed.
- File select/save: slot = 0929 (EOR 1 only) + (092A-1)*2 with 092A 0..2 (4E77, 4E92), 1..2 when saving (4E84). Stored slot number checked < 4 at 4C9D. Block moves 4C16 (7FEh bytes to slot) and 4D1A fixed length.
- Full bag window: cursor 15 x 2 (51F8, 51EC, 5206, 5217), discard goes to 2940+index, trash can blocked 5247.
- Equip screen: rows walked only over allowed entries (216B, 2188, 21E3, 220C). Scroll up/down does not re-check the row (1B67, 1B49) but empty slots are allowed on purpose (25A4-25FB). A worn item the member can't wear is sent to the first free bag cell (24E3-24F2); 224E gives a junk pointer when the bag is full, but 1C0E tests the bag count (0944 >= 30) first.
- Items screen: member row 0..2 or 3 (2A5D, 2A7E), bag 15 x 2 (2B67, 2B73, 2B84, 2BA2).
- Special screen: 092D = number of moves; with 0 moves the cursor would run free (354D-3553) but every member starts with a move. Known 7th move glitch is the same list.
- World map (module 2, 7B8E): node number comes from script constants or room exits (C0:462F, C0:3289), & 7F at 7D60. All 56 nodes decoded from FE:F830: every link stays in its own submap, flags checked at 8174. A and directions are blocked while moving (7E52) and while the zoom runs (8002). A stores only 40:30DE/DF and the event word 40:3000 (7F07, 7F0F, 7F2A). No indexed write by node except 2800/2820 (32 bytes each, at most 10 nodes per submap).
- Map from the X menu + flying map scenes (module 10h, 867A/8671): scroll clamped 40-C0 / 40-E0 (8F59-8F8A), all else fixed scripts.
- Star piece scenes (module 8, 54AC): star number is a script constant 1-8 (FD 4D 01..08), stored in $70D5 (54DB).
- FD 4C/4D/4E commands take constants only; list of all uses came from wm.D.
- Mine cart (module 9 / demo 0Bh, 925D and A851): whole module read.
  Track cell index = position & 3F0 for x and y (9D57-9D71), 4096 cells = size of the map at 7E:5C00. Items list 8 entries (A5BE, A10C). Item sprites 16 entries (B2C0, B302). Column buffer 0A67 & 1F (AEED). Road wave 0A63 & 3F (B001).
  Mushroom count 0A14 has no cap but only drives 8 pictures (9A6A) and speed; coins 0A0B are added with cap 999 (ADF5); time 0A09 capped at 8C9F (A37E). Results are plain stores to 40:3030/3032 (ADDC, ADE4). The pad script for the demo reads 9791+0A07, demo only (0A02).
- Block moves into bank 40 checked, source, target, length all constants: 4C16 (slot = bounded), A056 7000->7500 500h, A59C 7D00 1Eh, A7D6 5400 3FEh, B08E 5000 100h, B0A1 5100 100h, B0E7 5000 100h, B210 7D00 4Eh. (C8B5, CC0F, CEB7: see below)
- Mapping registers: Beetle Mania sets the CPU window $2224=2 (D483) and the second CPU's $2225=2 (D54A, D67E, D6AC). $2225 is put back to 1 after every task (C0:818C-819A). $2224 stays 2 until the X menu is left (C0:089A), so menu code that uses $6000-7FFF in a low bank would hit 40:4000-5FFF. To check: C2:A012 (item use) and C2:A01B (stat recount).
- Beetle Mania (D2FB-DDF9, second CPU, window $2225=2 so $6000 = 40:4000): CLOSED. 96 objects of 16h bytes at 40:4000-483F, cleared by the move at D57F (83Fh bytes, constant). Finder D75A uses slot counts and starts from ROM tables D79F/D7A3 (1, 5, 56h, 4 slots), returns carry when full. Star chain counter 0D stops at 0Eh (DAA3). Shell count limit 46h (D743), fill value capped 78h (DA36). Score is BCD, carry gives 99999999 (DBBA-DBC1). High score is copied to fixed 40:30E3-30E6 (D50B, D513). Mario's x 0-EF (D842, D84F). Hit counter E5 has no cap (DB27) but only sets the number of presses.
- C2:B94C (stat recount from C2:A01B) and C2:BE53 (item use): party writes are long 7E:xxxx,x, so the $2224=2 left by Beetle Mania does not matter there.
- Modules 0D and 0F (C673-D00A, D0A5-D2FA): no pad reads that index anything, block moves C8B5 (40:7800, 3FDh), CEB7 (same), CC0F (7E00 to 7C00, 1C0h) all constant. Argument $59 only indexes CB6B/CB79 with 0-6 from scripts. Bonus: 4F 0F leaves $59 unused in D0A5, so the stale argument does not matter.
- Module 0E (B59F-C671, intro after name entry): only pad read is the skip test B9B1-B9B8; scene index 0A80 walks the table BA1B; block move B8BD is 7E:A000 to 40:7800, 401h bytes, constant. CLOSED.
- Star piece scene and list (54AC-61EB): star number $70D5 from script constants 1-8. Sprite slots 3200 + 24h * n with n below 7 (0B52, 0B71). With $70D5 = 0 the list loop 562D-565D would run 65536 times (DEY from 0) and 0B71 would write 3200..55DB in bank 0 (3200 + FFh*24h), i.e. over the I/O registers. Needs $7062.1 set while $70D5 = 0. Only event 373 sets the flag (1E2E7A) and runs FD 4D 01 seven commands later (1E2E95) in the same script, no menu in between. CLOSED.
- Debug word C0:7FAC = 0C01, not zero, so the debug skips at 9A11, AE39 are off, B9A5 needs $42 instead.
- Block moves with a computed target (field code), checked: C0:AAE1/AAEB (tile copy, 20h bytes, target $70 = 4000 + slot*40h at A2FD-A304, lowest use is -400h at A5D6 = 3C00), C0:E959 and C0:EB3D (sprite copy, 20h bytes; record = 00:7100 + 20h*(n & 3F) = 40:3100 up, bank 40 target +360h/+380h), E946 (second CPU window, 00:7100+20h*(n&3F) = 40:3100-38FF, one page above the flags, never below). All lengths constant 1Fh. CLOSED.
- C1:3B8A/3B9D (battle text) have a length from $056A, target 40:6800; battle runs with the flags parked (C0:0778).
- C2:A01E (FD 4B, FD 64) is not a scene: it only adds EXP (C2:DC3C-DD76). EXP table FA:1AFF has 29 levels, level 30 needs 12805 so 9999 stops there; EXP cap 270F (DD0D, DD1A).
- Coins, frog coins capped 999 (C0:C442, C47E), max FP 99 (C4CC).
- Item and spell use from the menu (C2:BCCA, BCE6, BD1D): effect number indexes tables of 8 (BD45) and 5 (BD13) with no check, but every item (effect 0-7) and spell (0-4) in ROM (FA:014D, FA:20F1) stays inside. Handlers write only long 7E:00xx,x with x = the target pointers 0730-0734 (FA80, FB00, FB80). Those are always 3 for "all" items, even with 1-2 members, but the write back 7251-726E covers only $0925 members. CLOSED.
- Held item in the item menu: picked up from the 7E:2940 copy only (1EF8), bag at 7F:F882 is not touched until 7286; 0963 is cleared after use (2B55), so the cancel at 2A31 cannot put a used item back. CLOSED.
- Level-up bonus (C2:99CE, E218-E4C8): choice column 40:0068 kept 0-2 (E234, E244), handler table 3 entries (E4A3), member from $0820. Flags parked (C0:07FB). CLOSED.
- Credits (FF:A000): clears 40:6800-6FFF (AB1B), 40:3E00 block and a fixed list (AE84, list FF:B6F8); no direct joypad register read (4218-421F) in the 1,021 instructions mapped, its helpers in C2 (0018, 001E, 0021) and FF:B750 were NOT followed; flags parked (C0:07CB) and it is the end of the game.
- Minigames run by field scripts (Midas River, Yo'ster, derby): every script write goes to a fixed address (modules_counters.py), it was checked where the counters are written, not every script that reads them. Pointer-like commands: 49 (pack at $700E), 61/63 (dialogue number), FD 64 (EXP packet), A3/A7 (704x by number, closed in older notes).

## Result: no lead survived. Not read: credits helpers, C1 battle menus, the ROM data of the mine cart tracks beyond the parts quoted.
