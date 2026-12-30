# Swap without cutting a save (JP 1.0)

State of Dec 27 2026. 

## Goal
Open いれかえ (Swap) with 3 or fewer members by buttons only, no Reset during a save.

## Result: NOT FOUND
- More than 150 ideas closed by code or test (`ruled-out.md`).
- Overnight search, Dec 25-26: 142 million frames, 105 runs of 20 minutes, 30 start points before Bowser (presets 000-015 and 14 FORCED room starts), 117 rooms. Swap never turned on, 32 alarms, all false. Not reached: rooms 232 and 202. Random play, so not a proof.
- Random play found nothing here. Following one question through the code closed the most ideas.

## Facts
- $7062 bit 2 puts Swap in the menu. Its only reader is C3:157B; party size and members are not checked. Only event 1331 sets it (all 4,096 event and 1,024 movement scripts read). It is the floor trigger in room 202 (Booster Tower entrance), needs $7043.0, and adds Bowser two commands later with no wait. Nothing clears it.
- Entry 7 of the main menu list is the only way found into the Swap screen (C3:61EE).
- With 3 or fewer members in the party the cursor runs past the end. FORCED party of Mario + Mallow: Bowser joins 3rd, Swap on, trick works.
- In a fight the flags are parked at 7F:6000-743F (Swap at 7F:7062) and copied back after. FORCED: setting the bit there carries over, 5 of 5. The mine cart ride keeps them live at 40:3000.

## Open leads
| Lead | State |
|---|---|
| **Walk past Geno's floor trigger** (room 232, event 2448). The far trigger (event 2437) opens the way ($706E.4) and never checks for him, so Bowser would join 3rd with Swap on. Bowser is then in the party | HELD. 12,840 moves and 315 arrivals per ROM, 20,801 random tries: nothing got past. Reopen if Mario can get about 12 px more jump height (56 needed, 45 available), be moved more than one cell in a frame, or walk in 232 while a script runs |
| Object number 56 (38h): "move object number X" (commands 10-13, C0:3ECF) has no limit, 56 writes on $7062 | FORCED: 8 of 8 hit, Swap on in 4 of 8. DEAD from any script before Bowser: largest number found is under 38h. Event 3363 (Bowser's Keep) not followed to the end |
| Touches allowed while a script runs ($3176 = 2) | IDEA. Rooms 207, 68, 69, 72, 79, 80, 85, 289, 333 before Bowser. Short searches: overlaps, no Swap |
| Not covered by reading | most menu stores in bank C3, most fight handlers of the second processor, sprite copy C0:AADB, some jump tables |

## Files
- `ruled-out.md`: every closed idea with its reason and what reopens it
- Working folders: `early-swap-*`, `bowyer-trigger-2026-12-24`, `swap-no-reset-2026-12-25`, `swap-parked-flags-2026-12-25`, `swap-no-corruption-2026-12-25`, `smrpg-hunt-field` (overnight search), `smrpg-hunt-nocorrupt`

