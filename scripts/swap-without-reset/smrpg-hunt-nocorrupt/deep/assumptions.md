# Assumptions: what the hunt takes for granted, and ideas from the order of play (JP 1.0, code reading only, nothing run)
Dec 25 2026. No emulator started, no existing file changed. "Dead" = dead in the code that was read. Result: NO lead survived.

## A. Assumptions, most important first
1. **Geno can't be avoided by scripts, doors or the map. HOLDS in a separate check.** assume_reach.py was written from scratch and follows a "bit must be set" branch only if some reached script sets that bit.
   - Without 2448 and 2437: 294 rooms, room 202 and Moleville not reached. The extra rooms all come through the Kero pipe (event 3125, L301 to L401). With that closed: 94 rooms.
   - The map bit to Pipe Vault / Moleville, 706E.4, is set only by 2437 and 2448 (2 raw byte hits, assume_map.py).
   - Not modelled: flags set by number (A3/A7), flags set by movement scripts (none is a map bit), walls and heights.
2. **Mario can't get past the floor trigger of 2448 on foot. NOT PROVEN by code.** Only the earlier clip tests and geno.md / lead-checks.md support it. This is the assumption that matters most: the far trigger 2437 at (5,16) in room 232 never looks at Geno. It sets 706E.4 and opens the map (DE:C25F, C261). Getting past would mean Mario + Mallow, then Bowser = party of 3 with Swap on.
3. **Mallow can't be avoided. HOLDS.** Without 331: 25 rooms, 7 map stops. Bandit's Way bit 706D.4 is set only by 332 (DE:24B9), which needs 7081.6, set only after the join (DE:216E, 2190).
4. **Nothing lowers the party except Peach leaving. HOLDS.** All 14 uses of command 36 listed: leaves are 720 op 431 and 3598 op 115, both Peach. Leaving when not in the party skips the removal (C0:B6BD to B770, read again). 2288 (Mallow) and 2366 (Geno) are never placed in a room; 3090 is the debug room.
5. **The script decoder reads JP scripts right. HOLDS, with small errors.** Checked by walking the handler code of every used event command (table C0:C6A5, FD C0:C845) and movement command (C0:EEB1, FD C0:F0B1).
   - Every script ends exactly at its end. Only 2 jumps land inside a command (580 op 2, 1421 op 0, no Swap or party use).
   - Wrong: movement command 2A is 5 bytes (C0:D34F), the tool says 1. Used in movement scripts 409, 412, 726 only.
   - Wrong: five US-only length exceptions are applied to JP events 470, 1837, 1839, 3329, 3729. assume_special.py decodes them properly: 15 commands were hidden: no join, fight or warp. Flag writes hidden there: 707F.6 set and $7016 = 0 (470 op 54), 7068.0 cleared (3329 op 12). None is a Swap, party or map bit.
   - Command 89 can be 4 or 5 bytes (C0:242D and on); 112 uses, all decode cleanly with the tool's length.
6. **Swap flag has one setter. HOLDS.** Bytes A1 12 occur once in the script banks (DE:DF82). 273 clears only bits 4 to 7, 351 / 373 / 602 / 1132 / 1168 / 3598 set other bits of the same byte.
7. **Floor triggers always work when Mario can walk. PARTLY.** Gate read again: C0:826F-8299, C9:813C-81A6; objects C9:CCCE-CD28. They are off while a script runs with buttons on and $3176 = 0. In the rooms up to Mallow plus 202, 230, 232, only 297 (op 15) and 3598 (op 169) give direction buttons and then wait. Neither is near a gate. None in rooms 225-239 either. Scripts called as subroutines were not scanned.
8. Taken from other notes, not checked by me: a room change stops every script (C0:BAEF-BB28), the I-RAM writer list, the fight-side notes.

## B. Ideas from the order of play
| Idea | Verdict | Why |
|---|---|---|
| 1. Skip Mallow by inn, map or refusing him | dead | A3; answer B leaves 7081.6 clear, so 332 does nothing (DE:228E) |
| 2. Never do the castle scene 3598, keep it for a full party, so Peach's join writes past 5 members | dead | Mallow is only shown by 329 (DE:1DA6) or 328 (DE:1D47), both need 7081.3, set only by 3598 op 114 |
| 3. Stop 3598 between Peach's join (E0:7762) and leave (E0:7C5B) | dead | no return, jump out, fight or warp in ops 9 to 115 |
| 4. Peach leaves when she is not there | dead | A4 |
| 5. Another way into 232 or to its far side | dead by scripts | only event 2433 op 21 warps to (16,40) by the entry trigger; see A2 for walking |
| 6. Lose or run on a gate fight | dead | 331 and 332 have no fight; in 2448 Geno joins (op 88) before the fight (op 89) |
| 7. Fights where a loss counts as a win | real by script, no use | 1332-1337, 1396, 2066, 2068, 2161-2189, 2497, 2502, 2586, 3213, 3214 have no Game Over test. None changes the party |
| 8. Wake up in the wrong town's inn from a leftover town bit | dead | every setter that was read jumps into 273 (DE:0FDB or 0FF4), which clears all bits at DE:1039-1053. In 3644 each of the bits 7042.4-7 and 7042.3 is followed by a jump to event 736 (to DE:0FF4) before the next end. Its branches, and op 15 (7090.7), were not followed one by one |
| 9. X pressed on the frame a trigger starts | dead | scripts do start in the fade, but dialogue and menu commands wait for the menu to go |
| 10. Beetle Mania during a scene | dead | it is inside the X menu, which needs no main script running (C0:04DF-04E4) |
| 11. Menu command read one byte off while X is opening | real bug in code, dead | see C |
| 12. Star ending gives buttons back during a script (3079 op 7) | no use found | returns right after; no star seen near the maze; not fully checked |
| 13. Kero pipe to the late rooms | dead for Swap | not one of those rooms leads to 202; the pit is closed in lead-checks.md |

## C. New bug, code only: FD menu commands step back one byte too few
- FD 4A, 4C, 4D, 4E (C0:4699, 46C3, 46CD, 46D7) go to C0:4675; FD 65, 67 (C0:4914, 4946) go to C0:4A33. If $3178 is not 0 they do one DEY and wait. The command is two bytes, so next frame its second byte is read as a normal command (FD 4C 02 = "open shop 2", FD 4A = "fight").
- Would need: one of these commands running while the X menu is opening or closing.
- Killed by reading each use: earlier commands wait for the menu to be gone, and X can't open while a main script runs. Uses with no such wait: 2406 op 33 (over 1000 frames of pauses first), 3802 op 2 (credits rooms), 3079 op 5 (star end, starts only when $3180 = 1, C0:BBE6-BBEB).
- 1536 and 3090 have side entries past the wait, but neither is in a normal room.

## D. Not covered
- Walls, heights and clips in room 232 (A2). No code proof exists, only tests.
- Scripts called as subroutines that give control while waiting (A7).
- A3 / A7 flag numbers in the reach check.
- The branches of event 3644 (Marrymore hotel), where bit 7090.7 might be left on. No use for Swap: the hotel comes after Bowser.

## E. Correction
The first reach run got to room 202 without Mallow through the shared inn event. False: event 289 picks the town by room number. Fixed in assume_reach2.py.

Helpers: assume_lib, assume_map, assume_reach, assume_reach2, assume_special (.py).
