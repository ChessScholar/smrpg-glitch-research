# Can any reward be collected twice? (round 2 list, rows 7 and 10-12), 2026-12-25

**Result: no.** Each of the 8 untraced scripts has something permanent that stops a repeat, or repeats by design. Rows 10, 11 and 12 are safe too. Read from the JP 1.0 ROM. The scripts are the same on US (event 1169 has the same commands with different data).

## What makes a reward permanent
A script does not need its own flag. The game keeps two bit lists that go into the save file:
- **Object present**, BW-RAM $2D20 on, one bit per room object. Command F5 clears it.
- **Box still full**, BW-RAM $3D80-$3D9F, one bit per box (185 boxes). Command F7 clears it.

Save code C0:0C19-0C47 and load code C0:0D31-0D61 copy both lists. Leaving the room and save + reload keep them. A Game Over loads the lists and the items from the same save, so nothing is gained.

What can switch a bit back on: script commands F2, F3, F4, F6 and movement script commands F2, F3, F4, F6. All 4096 event scripts and all movement scripts were scanned (51,399 commands). One movement script, inside event 3729, did not parse to its end. Only event 1692 (Belome's fortune) turns one of these rewards back on.

## The 8 scripts
| Script | Rooms | Reward | What stops a repeat |
|---|---|---|---|
| 1546 | L137, L138 Land's End, L207 Bandit's Way | item in the box | box bit (event 33, F7) |
| 1808 | L421 Belome Temple reward room | item 0x6D or coins | box bit. Event 1692 refills one box per fortune, and a fortune costs 50 coins. By design |
| 1823 | L321, L455, L457, L458 Bowser's Keep, L475 Factory | item in the box | box bit (event 33, F7) |
| 2502 | L10, throne room in the intro | item 0xA0 after fight pack 160 | story. L10 is reached only through L2, L3, L4, L261, and L2 only from the new game event 4 |
| 2585 | L405 Booster Pass Secret | item 0x6C | box bit (F7) |
| 3238 | L27, L187 Sunken Ship, L358, L361, L383 Volcano | 1 Frog Coin | object bit (F5) |
| 3247 | L133 Sea, L185 Sunken Ship | item in the box | box bit (event 33, F7) |
| 3310 | L179 Sunken Ship | item in the box | box bit (F7). Event 3309 can show the box again but does not refill it |

## Rows 10 to 12
- **Row 10, event 1169 (L309):** safe. It works out $7024-$7028 again from byte $70B2 and zeroes $702A before counting. Byte $70B2 is set to 0 after the payout.
- **Row 11, event 3479 (L67, Midas River):** safe. The list's flag $7059.1 is a misreading (opcode D9 C9): it is **$7079.1**, and it means "ride paid for". The coin payout needs $7043.1, which event 1571 sets at the end of a run, 3479 clears after paying, and every room change clears. Event 3489 zeroes the coin count $702A at the start of each run.
- **Row 12, event 2630 (L92, casino):** safe. It reads your Frog Coins and refuses at 0 before every game, replays included.

## Extra leads, closed
Events 576 and 577 (L74) and 3124 (L302, L303) sit on objects that are not boxes. Their trigger type is 0. That probably means "cannot be touched", which was not tested. L74's two are also absent and no script brings them in.

## Test (FORCED: Mario's position was edited, the hits were button presses)
Save state 028, box of event 1546 in L137, 1 run each on JP 1.0 and US, same result:
1. Hit the box: item 107 gained, $3D86 went EF to CF.
2. Left to L138, came back, tried 25 spots under the box: no item.
3. Control: set that bit by hand, left and came back, same presses: a second item 107. So the bit is what stops it.

Not tested in the game: the other 7 scripts, a Game Over, and save + reload (those rest on the code). `scripts/t3.py JP` or `US` repeats the test from the work folder `smrpg-hunt-twice\scripts`.
