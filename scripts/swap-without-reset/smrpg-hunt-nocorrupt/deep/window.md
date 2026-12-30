# window.md - memory windows, interrupts, two processors, nested parking (JP 1.0, code reading only)

## Ideas listed before starting (cheapest first)
1. Window left on another block when a module returns to the field ($2224), so $7062 writes go elsewhere or strays land on 40:3062.
2. SA-1 window ($2225 = 2, 3 or 8F) still set when field SA-1 code runs again.
3. Interrupt handler (NMI, IRQ from SA-1, SA-1 NMI) running inside a window switch or inside a park or restore copy.
4. SA-1 job still running while S-CPU restores I-RAM 3490-36FF. First suspect: C0:059D starts job 0E, C0:05A0 restores at once.
5. Lost or doubled SA-1 command: $3000 written while the last job is still finishing (STZ $00 at C0:8169).
6. Modules that run WITHOUT parking but write over 7E:3000 (C2:A01E, C2:0006 at every room load, C3 modules 00 0A 0C 0E).
7. A module that uses its own parking copy (7F:5000, 7F:7440, 7F:D200) as work space.
8. Event started during the X menu fade-out ($3178 = 1 lets threads and touches run), then menu + event overlap.
9. Two threads asking for two modules in the same frame (park twice, or module inside a module's reload).
10. Silly: the wait type survives the module (thread runs the module twice, second time with stale $58/$59).
11. Silly: write protection size $2228 = 05 or bitmap mode 8F making a write land in the wrong place.
12. Silly: RAM code at 7F:F760 (wait routines) sits right below the save image 7F:F800; something overwriting it.

## Notes so far
- S-CPU main loop C0:02C3 on; frame routine C0:05CD; modules served inside event threads C0:3D1E; X menu C0:0579-058E.
- NMI is off in the field ($4200 = 1 at C0:0203 and C0:08A1); the field NMI body is one RTS (C0:0691).
- Before every park: C0:0939 waits for the SA-1, sends job 3 (SA-1 SEI, C0:81A4), S-CPU SEI and $2201 = 0 (C0:0276), waits again. So SA-1 is idle while parking.
- After every module: C0:088E sets $2224 = 1 (C0:089C), waits for the SA-1 (C0:08A4), restores vectors, job 2, waits again (C0:08D4), only then 0997/09B4 copy back.
- SA-1 module programs run as job 1 and always come back through C0:818C, which sets $2225 = 1 (C0:819A).
- SA-1 handshake race (S-CPU reads $3001 before the SA-1 clears it): SA-1 poll loop C0:816F is 6 cycles, S-CPU needs JSL + LDA first. Not reachable by timing.
- Nested parking: 084D is called only from C0:058B, 0833, 3D77, 3DA6; 094F only from 0778, 07CB, 07FB. No bank other than C0 calls them, C0:0000 services 0-7 do not park.
- X menu overlap: event commands 48-4F, 60-63, 68, 70-7E, FD4A, 4C, 4D, 4E, 65, 67, 50 (bag full) all test $3178 and retry. Unguarded: FD4F (C0:46E1), 36, 64, flags, items, FD4B, FD64.
- C2:0006 (every room load, C0:03F2) is an empty stub.
- LEAD being followed: Beetle Mania sets $2224 = 2 (C3:D485) and nothing in bank C3 sets it back. The X menu then runs with $6000-7FFF pointing at 40:4000-5FFF until C0:089C.
- Beetle Mania window leftover CHECKED: it leaves by C3:D6D4 JMP $15CF with $2224 = 2 still set (real oversight). But bank C3 reads story bytes with long 40:xxxx (Swap at C3:157B), and the only
  bank-00 window uses in C3 are Beetle Mania's own (C3:D4FB, D501, D6ED, D702). The field service that would pack Mario's position through the window (C0:0B43, service 6) is called from C3:5064 only, the save module. C0:089C repairs it on leaving.
- $70A9 also has a CODE writer: S-CPU interrupt handler C0:9620 stores (new object index + 0Dh) when something is created. Bound: C0:932C (index < 23h), so at most 2Fh, never 38h (Swap). Closed.
- S-CPU handlers for SA-1 requests (table C0:83AE) save registers but use $80-85, $A0-A8 and $3048-3054; threads only run while the SA-1 is idle (C0:05F1 wait before C0:0601).
- Next: C3 modules that unpack to 40:3D00 (C3:B937, C3:CE64) and 7F:0000 (C3:B7CC); saved box bits sit at 40:3D80 and are NOT parked by C0:084D.
- C3 modules never write the parked copies: all long stores to bank 7F in C3 go to 7F:F8xx (list by byte search), C3 never sets DBR = 7F, its MVNs to 7F all go to F8xx, the one unpack to 7F:0000 (C3:B7CC) is the title demo module 0E.
- Unpacks to 40:3D00 are only in module 0E (title demo, C3:B937) and 0D (ending scenes in rooms 496/505, C3:CE64).
- FD4B / FD64 (EXP, C0:07D8 / 07E2) do not park but C2:DC3C only writes $4F, $70-8E, $0810-0834 and 7F:F800+.
- NEW QUESTION: which field code can write 7E:3000-3FFF live (never parked in the field)? Walk all S-CPU field code with bank tracking (window_walk.py).
- Walk result (window_walk.py, 64k states, banks C0 C9 DD, S-CPU side): no field store has a base inside 7E:3000-3FFF. Nearest: palettes up to 7E:29FF (C0:2703-27F7, base max 23E0 + 600), dialogue tile map 2A04/2A44 + 8-bit row index (C0:5C90, 5CA0), inserted text 2D00 + at most FFh (C0:6032). The only writers are the build C0:9968-998C and the restore C0:09C0.
- SA-1 commands sent without a wait right before: 07/08/10 (new frame or load, SA-1 idle by order), 12, 04, 13 (room load), 16/17/18 (thread code, SA-1 idle), 19 at C0:331E. Only 19 (Mario's pose, C0:9EBF) could be posted
  while job 11 is still finishing (paths C0:054A with $3180 = 0 and C0:056A after a scripted World Map). If lost, only the pose is wrong. No use.
- C0:0591 (Exor scene, FDF8): job 0E runs while C0:09B4 restores I-RAM 3490-36FF. Job 0E (C0:824E) only touches 6000-6008, the party followers and I-RAM 0470-048F. No overlap. A full room load follows.
- NEW IDEA (found while bounding menu writes): the C3 sprite list is 40:3800 + 6 x count ($B0), C3:0565-0582, no cap seen there. 128 sprites reach the sine table 40:3B00, 235 reach the saved box bits 40:3D80-3DBF
  (saved, and not parked by C0:084D). Beetle Mania draws its shells and stars on the SA-1 side with the same list. Reading its object limits next.
- Sprite list idea CLOSED: the counter $B0 is reset every frame by each menu loop (29 STZ $B0, e.g. C3:D4B5 and D51E in Beetle Mania). Beetle Mania has 96 object slots (C3:D7BC, DDA3), one sprite each (C3:DDE8), so the list ends below 40:3B00.
- Beetle Mania objects live at 40:4000-483F (window 2, C3:D576-D57F), on top of the source of the room table. Checking that no path copies 40:4000 to 7E:3000 (C0:9958) without rebuilding it first (C0:9870).
- Loose ends closed: C3 menu code runs with data bank 7E (C3:004F-0052), so short 6000-7FFF addresses there never go through the window. Exit list at 7F:F400: at most 30 entries (room 35), ends at 7F:F4B4, below the RAM code at 7F:F760
  (window_exits.py, table DD:2D64). The exit map at 7F:D200 is under the parking copy, but all four room paths pass C0:042C -> C9:6C6F, which rebuilds it. Room table source is always rebuilt by job 07/08 (C0:81E9 -> 9870) right before the copy.
- NEW IDEA: event command 88 (C0:4CB1) appends a 14-byte upload effect at $0100 + 14 x $03EA and command 89 (C0:4CDC) appends a 16-byte palette effect at $0158 + 16 x $03ED. Neither checks a maximum.
  7th upload effect lands on the first palette effect ($0158), 9th palette effect on $01D8. The palette effect record holds a pointer ($0A,x) that C0:26E5-27FD uses as a bank 7E write address. Checking which events can add effects again and again.
- Correction to the exit list note: 30 is exits only. C9:6CB8 adds the room's event triggers to the same list; tables.md counts at most 46 cells together (room 41), so it ends at 7F:F514, still below 7F:F760.
- Commands 88/89 (no cap) CLOSED: tables.md already covered them. A separate count of users (window_pal.py) agrees: no script uses 88, and the biggest batch of 89 is 7 at once (events 329, 331, 1571, 3480, 3499, 3508, 3658),
  which with one from the room is exactly the 8 that fit. The timing argument was not rechecked for the second batch.

## Result
No lead survived. Real oversights found, all harmless as far as read: Beetle Mania leaves the S-CPU window on the wrong block until the X menu closes (C3:D6D4 to C0:089C); C0:059D starts SA-1 job 0E while I-RAM is being restored;
job 19 at C0:331E can be posted while the SA-1 is busy (pose only). Nothing reaches 40:3062 or 7E:3000.
Not covered: SA-1 side indexed writes that start below 40:3062, battle code C1/C2 and credits bank FF, events started in the X menu fade using unguarded commands (36, flags, items) room by room.
