# irq: fight interrupts, job pointers, tutorial scripts (JP 1.0, code reading only, nothing run on an emulator)

Result: no way found to Swap with a small party, story flags or a party change. One open lead (a shared random number routine in fights) and one small side find (skipped Swap tutorial).
Tools: irq_posts.py, irq_c2walk.py, irq_c3nmi.py, irq_tasks.py, irq_entry.py, irq_shared.py, irq_race.py, irq_window.py. Times and odds below are calculated from code, not measured.

## OPEN LEAD 1: the fight's interrupt changes a random number that is being made
- Every drawn fight frame the interrupt C2:8F68 calls the random routine with limit 100 (C2:903C-903F -> 05FB) and then the pad read (9042 -> 05EB). Both write $40, $44, $46 and use $80-$87.
- The main fight code uses the same bytes: C2:B2C6 (STA $44 at B2C8, STA $40 at B2D2, JSL C0:0000, LDA $46 at B2D8), C2:05FB, C1:0E02. The service reads $40 at C0:0014 and $44 at C0:005A.
- No lock found: $3046 is only set by the interrupt itself (8F7D, 904B) and at fight start (8D24); $0B66 only at start (8D27, 8E1A).
- Interrupt after B2C8 and before C0:005A: the answer is 0-99 whatever limit was asked for. Between B2D2 and C0:0014 the main call even turns into a pad read (the interrupt left $40 = 0), so $46 holds the interrupt's own number.
- Interrupt later in the call: $80-$87 and $4202-$4216 are changed in the middle of the maths. Result not worked out.
- Window: about 150 instructions, about 500 CPU cycles (irq_window.py), roughly 1% of a frame.
- Against it: the main loop waits for the interrupt (8E68 -> 02E0) and then runs the fight script at once (8E1D -> 0BDF), so calls normally come early in a frame. It needs a pass that runs longer than a frame. Sound loads turn the interrupt off and on in the middle of a pass (5FC7 / 5FD7, 6001 / 6011) and the script goes on from there (0C53).
- What a too big number does:
  - Target picks (ABD4, AC23, AC72, ACC1, AD14, AD63, ADD9, CD0F): word $0760 + 2 x number becomes the target $0730, so $0760-$0826 instead of at most 5 entries. No range check at ABD9. Later code writes to 7E:0000 + target + 00..7A (for example C5D3, C5F9-C638, BF73).
  - Known words there: $0770-$0778 and $078E hold real targets. $0800-$0808 hold a copied routine (8CBE-8CDE, source 8F45) = E208, CD20, 3060, FBD0, 6B28. A zero counts as "no target" in the attack code (A410).
  - Of these FBD0 is the nearest thing to a payoff: it lies inside a party member's fight record (FB80-FBFF) and reaches into the next (FC00).
  - $7062 (Swap, story flags) is not in bank 7E, and flags are parked in 7F in fights, so this write does not reach them directly.
  - "One of 3 attacks" (A432): reads up to 99 bytes on in the enemy script. The attack table F9:6554 has all 256 entries, so only an odd attack is used. "One of 3 spells" (A6F4) is the same idea; its table was not checked.
  - Hit rolls (B2F2) only compare. Damage roll (B2DD, C263) can come out up to 99 too high.
- Cheap test: during normal fights, log the scanline of every entry to C2:B2C6 / 05FB and the return address on the stack at C2:0656. Dead if no call ever ends within about 3 scanlines of the interrupt. Then force one: call the interrupt at B2D2 once and see where $0730 points.

## OPEN LEAD 2 (small): Beetle Mania text replaces the Swap tutorial
- The X menu start checks "Beetle Mania owned and high score 40:30E3-30E6 all zero" (C3:15A2) and then loads script 4 (15CC), over the tutorial that event 1331 asked for (FD 4C 02).
- Should give a free X menu inside event 1331 the first time. Swap (op 48) and Bowser (op 50) are already on, so no use for the goal is known. Whether Beetle Mania (event 351) can be bought before event 1331 was not checked.

## CLOSED: interrupts and job pointers
- $306E / $3070 / $3072 / $3076 are set at C2:8CF3-8D02 before the interrupt is first turned on (024E through 8E14). Menus leave junk there (C3:06D7, 5885 and others use them for maths), but it is overwritten first. Same in the level-up scene (9A4B-9A57, on at 9B7B) and the credits (FF:A6B2-A6BE).
- Half-written pointer: $306E is written before the job number, and the caller waits for $3060 = 1 (routine $0800 from 8F45). No second job is posted in between.
- Job running on after a fight: the last job is always waited for; module exit C0:088E waits for the second CPU and puts the handlers back. $306E and $3005-7 stay stale, but no field code posts job 1 (irq_posts.py), and every poster sets its own pointer (C1:0262, C3:0651, C2:8C9A, 99EF, FF:A656).
- Fight interrupt C2:8F68: posts no job, does not write $306E; writes graphics registers, $0706, $3040-$304C, $3200-$32E0, its scratch and pad history 40:3E00-3EFF. Level-up 9C9D and credits FF:A899: same kind.
- Copy routine in shared memory $3062-$3065 (called at 874B, 87AD, 880F, 8871) is rewritten by each job before use (7E83).
- Field: number $70A9 is written from an interrupt (C0:9620) as object number + 0Dh. deep/window.md already bounds it at 2Fh, never 38h (Swap).
- Menu interrupt also clears $40 (C3:0113). Saving is safe, the interrupt is off (5059). Service 7 (4687) only checks for a multitap (C9:E025). Service 2 (unpack graphics: 6D14, B587, B7CC, B937, C142, CCB0, CE64, D09F) could at worst be skipped; targets are 7E, 7F and 40:3D00 graphics buffers.
- Menu task queue: remove routine C3:018A returns at 019D without PLP if the task is missing, so it would jump to a wrong address. All 4 callers (1891, 48E2, 606B, 8FD7) remove a task that is always queued. No trigger found.

## CLOSED: tutorials (player C3:736F, table C3:DDFA, presses at op 4 = 7469)
- Presses go through the normal menu code, so they can do nothing a player's own presses cannot. Only extra write: cursor $0928 = 0 or 1 (7592); the list always has 5 rows or more. Cursors are cleared per screen (7321).
- Tutorial 0 (event 3598 op 198; script DE04): Down x4, Up, A (Equip), puts on the first allowed weapon, takes it off, lets the player put it on, X. Event checks for no weapon and item 5 first. Without a weapon it only moves an empty hand.
- Tutorial 1 (event 1396 op 38; DF6A): Items, picks the first cell and puts it back; then the player presses A three times. Worst case: uses the first usable item. Empty bag: leaves the menu early. Gear in the first cell: error sounds, the real bag 7F:F882 is not changed.
- Tutorial 2 (event 1331 op 56; E0A5): 7 x Down, A, then trades places 1 and 3 and trades them back. Net zero for any party size. Needs the Map and Stars rows ($7062.0 and .1); no command that clears them was found. Without one of them it would open Items and could use one item.
- Script 3 (hidden code, 16E4): Status and back. Script 4 (15A2): text only.
- Scripts 0-2 have no END and stop by pressing X (16B0). X is only ignored in Equip and Items while $0964 is set (16 frames) or the page scrolls (2735); every script waits longer than that before X. No lost X found.

## NOT COVERED
- How late in a frame the random calls come (needs an emulator). What is in $077A-$07FF during a real fight.
- Fight script commands 6A and 6B (random number into a script variable, C2:4375 and 439A): where they are used and whether the number picks from a table.
- Jump tables C2:A0AB, A0DE, B3D5, BCBE were not walked in the job-post search. Scenes C2:0000 / 0003 only walked for job posts.
- Second CPU side of the $304C / $304D messages was only partly read; a miss would hang the game.
- Start conditions of event 351; second path of event 3598 at 207594.
- C3 interrupt tasks were checked for job posts, not for every memory write.
