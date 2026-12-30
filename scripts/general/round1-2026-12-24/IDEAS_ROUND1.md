# Round 1: 15 places the game trusts something it does not check (JP 1.0)
Score = payoff (1-5) x chance (1-5) / cost (1-5). Scores are judgement, not measurement. "2 systems" = combines two systems never meant to meet.
Tests that wrote memory are marked FORCED. Nothing here is REAL.

| # | Idea | Trigger | Payoff | Cheapest test that kills it | Score | Status |
|---|---|---|---|---|---|---|
| 1 | Pause menu holds an item list copy while field scripts change the real one (2 systems) | X just before a script gives or takes an item | item copies | compare field memory over 200 frames with the menu open | 10 | DEAD |
| 2 | Game Over keeps EXP and stats, so maybe items too (2 systems) | gain items, lose, Continue | item or coin copies | lose a forced fight, compare the bag | 10 | DEAD |
| 3 | Timer script started in one room fires in the next (2 systems) | leave the room with a timer running | wrong warp | list timer scripts that outlive the room and look for warps, fights, items | 10 | DEAD by code |
| 4 | Battle script command that stores the bag at $7E:E7E0, blanks it, later puts it back (C2:AEBA) (2 systems) | end or change the fight between the two halves | item copies or leftover memory as items | list every battle script that uses the command; is a store always before a restore? | 8 | untested |
| 5 | Script coin charges stop at 0 instead of refusing | buy with too few coins | free goods | check each charge for a balance test | 6 | DEAD by code |
| 6 | Super Star outlives a room change and meets that room's scripts (2 systems) | carry a star through an exit | touch triggers skipped | carry one by buttons at Land's End (save 029) | 6 | untested |
| 7 | Rooms that let a touch script and a floor script run together (command FD 42), sharing the scratch value $7000 (2 systems) | step on a trigger as an NPC script pauses | wrong branch, wrong amount | scan those rooms for a value read after a pause | 5 | scan: only event 3623 (L125 Pipe Vault), looks harmless; not run |
| 8 | Battle item use trusts slot number $072C chosen earlier (C2:BDF7) | bag changes between choice and use | wrong item used or erased | watch $072C and the bag through one turn with a Freebie | 4 | untested |
| 9 | Set-flag-by-number command has no upper limit (C0:BC4F) | get a big number into $7000 first | writes outside the flags | trace the number in events 1553, 3074, 3085, 3210, 3348, 3369, 3375 | 4 | untested |
| 10 | Box script waits 5 frames, then reads box id $70A8 and prize $70A7 | touch another object in that gap | wrong prize or box | write a different $70A8 in the gap | 4 | untested |
| 11 | Forest Maze stump trusts leftover $7045 bits from the Casino or Factory (2 systems) | a late save with $7045.2-.4 set, then the trunk-room stump (L242) | wrong warp inside the maze | set the bits, use a stump | 3 | FORCED, works (.2 to L229, .3 to L231). Bits .0/.1 are reset on the way in, so the flag left by Bowyer is DEAD. No forward skip seen |
| 12 | Blackjack total $70AD is also the menu position in Johnny's room (2 systems) | leave blackjack with 7 or more, go to Johnny's room | wrong text; confirm falls to the default warp L180 | set $70AD = 20 in L28 | 3 | untested |
| 13 | Marrymore night count, blackjack total and Forest Maze trunk number share $70AC (2 systems) | carry one into another | wrong count or trunk | list which entrances reset it | 2 | partly read; L5 and L64 reset it |
| 14 | Coins from boxes need a free object slot (command 3F) | fill every slot, hit a coin box | box not used up | fill slots, hit the box, check $70DA | 2 | untested |
| 15 | Script item gifts do not check for a full bag | arrive with 29 items | gift lost, story flag still set | fill the bag, take one gift | 1 | untested |

## How the dead ones died
- 1: menu opens 10 frames after X. With it open, 0 bytes of $2000-$31FF changed in 200 frames (saves 002, 013, 045). The item copy is made after that freeze.
- 2: FORCED fight from save 025. Coins, Frog Coins, items and gear all went back to the save. EXP and an edited defense stat stayed.
- 3: every plain background script (180 uses) carries the return-on-exit bit. The timer scripts that lack it hold no warp, fight or item. Bit meaning is from Lazy Shell's table, not tested.
- 5: all 7 charges without their own balance read call event 274, which reads coins and refuses.
- Also dead: background scripts overwriting the main script's $7000. Each script thread has its own copy (C0:3E60). Only main and room-entrance threads share one.

## Which method paid
Code and script reading: 1 working wrong warp (FORCED), 6 ideas closed. Emulator tests: confirmed the warp, closed 2 ideas. No blind search was run.
