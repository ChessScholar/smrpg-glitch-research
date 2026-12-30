# iram: stray writes to party size $3032 and members $3033-$3037 (JP 1.0, code reading only)

CPU map: S-CPU boots at C0:0088, stack $1FFF (WRAM), D=0. SA-1 starts at C0:8000 with stack $07FF (= $37FF), D=0 (C0:8004-800B).
So for SA-1 code `STA $32` IS a write to the party size. SA-1 also reaches it as $0032, $3032, 00:0032, 00:3032 and mirrors.

## Ways this could break (written before looking)
1. SA-1 code using direct page $2F-$37 as scratch (STA $32, 16-bit STX $31 ...).
2. SA-1 code writing `dp,x` / `$0000,x` lists that start lower and run long (sprite lists, touch lists).
3. Pointer writes in SA-1 code where the pointer is small or 0 (null pointer = I-RAM $0000 + y).
4. S-CPU job blocks at $3000,x with an unchecked index, or 16-bit writes at $3031.
5. Party "leave" command called for somebody who is not there: does it lower the size anyway? (720, 3598)
6. Mario-only reset / demo / Game Over / intro scene leaves size 1 with Swap still on.
7. Object number negative: 40:2000 - 60h*k or $6000 - 60h*128 = $3000, object field 32h-37h = the party bytes.
8. SA-1 stack ($37FF down) running into data, or a stack pointer moved into I-RAM $30xx by the S-CPU.
9. SA-1 DMA or character conversion with an I-RAM target near $3000.
10. Swap trade itself with duplicate or missing members at size 4 or 5.
11. Fights and level-ups that swap the member list and put it back later.
12. Two CPUs writing the same byte in the same moment (read-modify-write race).
13. Menu job writes back a stale copy of the size ($0925) at closing.

## Part 1: SA-1 side (tools: iram_mapb.py = code map with data bank + direct page, iram_storesb.py = all SA-1 programs, iram_listb.py = stores that can reach I-RAM)
- SA-1 runs jobs from the table C0:8376 (mailbox $3000). Job 1 jumps to $3004-$3007 = a second program: battle C2:0692 -> ($306E), battle drawing C1:02A0 -> ($3098, D=$3000), menu/minigames C3:0651 (Y = routine), credits FF:A51E.
- Direct stores to $32-$37 found in all of them: only C0:0ABE/0AC2 (Mario alone), C0:B5CC (join), C0:B766/B76E (leave). None in battle, drawing, menu, minigame, credits.
- Leave (C0:B6A7) does NOT lower the size if the member is not found (C0:B6BD -> C0:B770). So idea 5 is dead.
- Mario alone C0:0ABC is only called by jobs 7 and 8 (C0:81C2, C0:81D8) and both call the flag clear C0:BC26 next. Idea 6 dead for those callers.
- Object number to pointer C0:E45A gives $6000 + 60h * (0..255), never I-RAM. Idea 7 dead for this path.
- SA-1 stores through an index or pointer: decompressor C0:F782/F7AC always gets bank $25 = 40 (only setters C0:2CF2, C0:81AB); sprite list C0:6BE2/6C57/6CFC goes to $7A00-$7FFF window (40:3A00+); battle pointer $E8 = $7000 window, $B4 = 40:5000; menu [$60/$64] = 40:xxxx. None can reach I-RAM $32.
- Object fields 32h-37h (dp,x stores C0:8E1E, C0:9455, C0:E0D9, C0:E38B-E393) need X = 0 to hit the party. X comes from C0:E45A or $7E/$1C, always a real object base. No null pointer found.
- Graphics DMA into I-RAM: only C2:9E07-9E25, target $3400, 2-colour format, title/battle side. Not near $3032. Idea 9 dead.
- S-CPU: direct page $3000 only in the wait loops C0:09F8 and C0:0A49 (they write $4C, $4D, $50) and C1:02B0 on the SA-1 side. No $32-$37 write. S-CPU stack $1FFF (C0:008A, C0:571D), coroutine stack $06F0 (C1:0313), all WRAM. SA-1 stack $07FF. Idea 8 dead.
- S-CPU absolute/indexed writers of $3032-$3037: load C0:0C60-0C8C, demo fight C2:9236-9256, Swap trade C3:63BC/63C0, and dead code C2:DDB9-DDC8 (no jump, branch or table word points to it).
- Demo fight party (pack FFFF only, C2:90AE -> $0B64) is put back in the same routine (C2:924D-9256), nothing can open in between. Idea 11 dead.
- Party and flags are only loaded together: C0:034B (party) and C0:035C (flags) in one path; pack C0:0B43 also packs both. No path loads one without the other.

## Side find: sprite draw list has no cap (C0:6BE2, C0:6C57)
- Every drawn thing adds a "group" (count $90 = $3090). Lists hold 64 entries of 2 bytes: $7A00,7A80,7B00,7B80,7C00,7C80 and the order list $7D00 (C0:6E27-6E39).
- Group 65 and up writes the order list on $7D80+ = 40:3D80+, the saved box/touch bits that go into the save file (C0:0C2F).
- Groups per object: body C0:AC51, split half C0:B21F, shadow C0:B394. Room overlay tiles (list 40:7B00, count $0104) add one each when on screen: C0:B516.
- S-CPU message handler (C0:0692, table C0:83AE) writes only $3050-$3085.
- Fights/menus park I-RAM $3490-$36FF only (C0:097B-0984 -> 7F:7440), the party bytes are never copied away and back.
- Menu size copy $0925 is read live from $3032 at C3:71CB on every opening, and the slot list 7E:FA80 too (C3:71F8).
- Animation script "store" commands (C2:29A6) CAN write to bank 00 at a fixed script address (type C, C2:2B0E). Byte search of C2, F5, F6, FA, FF: only reads of $3014 (pad) and none at $3030-$3037.

## NEW IDEA 14: lost SA-1 job (mailbox race)
- Join/leave are SA-1 jobs 16/17 posted by the S-CPU at C0:421F / C0:4200 with NO wait before the post.
- When the SA-1 finishes a job it does STZ $00 (C0:8169). A job number written while it is still busy is thrown away, and the S-CPU wait (7F:F760 = C0:09F2) then sees "idle" and goes on.
- If the post in event 1331 op 50 (Bowser joins) got lost: Swap on (op 48), no Bowser, party of 3 = the goal, in a clean save.
- Proves it wrong: the SA-1 is always idle whenever a script command runs.
- Idea 14 CLOSED for join/leave: scripts run after C0:05F1 (wait for SA-1 idle, 7F:F7B2 = C0:0A44) and each post waits after (C0:4205, C0:4224). Same result as engine.md.
- Side find groups: shadow is drawn only when the object is off the floor (C0:8904/891C compare $4E with $04), so 2 groups per standing object. Static count (iram_groups.py / iram_groups2.py): one screen max 63 even with 3 groups per object, 44 with 2. Under 64. CLOSED (script-made objects not counted).

## Idea 15: tile count of a group wraps at 64
- C0:6DAB takes count AND 3Fh into $78, C0:6E1E DEC $78 / BNE. Count 0 = 65536 rounds of a copy to $0000,y (bank 00, Y up from $7440, wraps over $0000-$37FF = I-RAM). INC at C0:6CD8 has no cap at 3Fh.
- Proves it wrong: no sprite puts 64 tiles in one group.
- Idea 15 CLOSED: iram_tiles.py, all 6127 sprite shapes: at most 32 tiles in one shape (971 grid shapes put out 4). Overlay groups 4 (C0:B519-B561). The star piece scene (job 0Fh, C0:73BB) shares one group: caps 20/12/8 (C9:EF8C, EFD7, F021) + 7 + 6 + 6 = 59, no button input.
- Star scene: the 28 sparkles (C9:F453, F79D) start only after the flying stars are cleared (C9:EC7F-EC85 before ED4F->F71F; EA8F with 6004-6006 = 0), so 59 stays the top.
- I-RAM routine $0460 = seven bytes copied from C0:B8AF (LDA #$001F / MVN E8->40 / RTL), destination bank 40. Not a way in.
- C1:3C6D, C1:8406, C1:874B: X starts at 0 (C1:3C1B, 835F, 86D0) and goes up 2 per line from $3300. Away from $3032.

## Swap at party size 4 or 5 (C3:61EE-6403)
- Right column has $0925 - 4 as last row, left column rows 0 and 1, moving right clamps (C3:632C). Trade swaps two list spots (index 2*$0929 + $092A + 1, C3:6411) and the two 80h records (C3:63E6-63FC). It never writes $3032. Double or wrong members only trade places.

## CONCLUSION
No event found that lowers $3032 to 3 or less after Bowser joins, and no stray writer. No lead survived.
