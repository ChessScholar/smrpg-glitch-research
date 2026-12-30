# What the endless Swap cursor writes: scripts

What came out: [docs/save-cut/swap-cursor.md](../../docs/save-cut/swap-cursor.md) and the full log [findings/swap-cursor.md](../../findings/swap-cursor.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [swap-write-2026-12-24](swap-write-2026-12-24/) | What one trade writes and what survives |
| [swap-story-flags-2026-12-25](swap-story-flags-2026-12-25/) | Story flags set by the cursor: Moleville to Smithy's Factory |
| [credits-warp-2026-12-25](credits-warp-2026-12-25/) | From Tadpole Pond to the ending |
| [smrpg-hunt-swapleft](smrpg-hunt-swapleft/) | Helper files the credits search needs |

## swap-write-2026-12-24
Notes: [NOTES.md](swap-write-2026-12-24/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [freeze.py](swap-write-2026-12-24/freeze.py) | spot 5 = 3rd enemy. mode 'real': JP save 13 after a real fight. mode 8 / 102: that enemy's ROM stats poked into the 3rd-enemy block before opening the menu (extra FORCED ... |
| [live.py](swap-write-2026-12-24/live.py) | LIVE TEST. FORCED: $7062.2 poked, then buttons only. |
| [saveload.py](swap-write-2026-12-24/saveload.py) | save at the block with buttons, then power cycle and load it. Everything stays in emulated memory (no file written to any saves folder) |
| [small.py](swap-write-2026-12-24/small.py) | size 1-2 parties: swap a REAL member (size 2: spot 1 = left row 0; size 1: spot 0 = right row 253) with spot 174/176 |

## swap-story-flags-2026-12-25
Notes: [SWAP_STORY_SKIP_RESULT.md](swap-story-flags-2026-12-25/SWAP_STORY_SKIP_RESULT.md), [disproof-check/NOTES.md](swap-story-flags-2026-12-25/disproof-check/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [dumpmenu.py](swap-story-flags-2026-12-25/dumpmenu.py) | save the 64K the swap cursor can reach (7E:FA80 on) with the swap screen open, from a saved state in several places |
| [prim.py](swap-story-flags-2026-12-25/prim.py) | BUTTONS ONLY from the card. mode swap: lowest member (Geno) &lt;> spot 174; mode ctl: open and close the swap screen only. Then world map to Mushroom Way, walk out ... |
| [t4.py](swap-story-flags-2026-12-25/t4.py) | buttons only from the card: swaps 225&lt;>172 and 228&lt;>178 in one menu visit, Rose Town, Vista Hill, Bowser's Keep, straight back out, then try the next map stop ... |
| [t8.py](swap-story-flags-2026-12-25/t8.py) | buttons only: after the skip, go back to the Moleville inn, save, power cycle, load, walk to Smithy Factory on the map again |
| [t9.py](swap-story-flags-2026-12-25/t9.py) | presses only, fixed list, no reading of memory to steer the menu; rhythm from the command line. Ends with the two flags checked after Rose Town and the Keep |

## credits-warp-2026-12-25
Notes: [CREDITS_WARP_RESULT.md](credits-warp-2026-12-25/CREDITS_WARP_RESULT.md)

| File | What it does, in its own words |
|---|---|
| [cr9.py](credits-warp-2026-12-25/cr9.py) | arg save: with the AF word prepared (FFF9), save at Moleville, power cycle, reload, last swap at Tadpole Pond |
| [full2.py](credits-warp-2026-12-25/full2.py) | credits route that only uses story-flag memory ($7089/$708A), from the card with buttons only; records the exact input list (dead ends removed). args: id, first wait ... |
| [g10.py](credits-warp-2026-12-25/g10.py) | miscounts on the credits route: args k (which menu) then d1,d2 pairs |
| [g13.py](credits-warp-2026-12-25/g13.py) | written steps 13 to 16 played as written, after a real reload: first a miss, go back one screen, come in again, X at n frames after first light |
| [g9.py](credits-warp-2026-12-25/g9.py) | exact moment for the last X at Tadpole Pond's second screen, counted from things a person can see. arg: extra frames the direction is held after the room changes |
| [junk.py](credits-warp-2026-12-25/junk.py) | which warp-record words does the game itself set? battery RAM outside the save slots filled with 00 / 55 / FF, load the file, compare |
| [near.py](credits-warp-2026-12-25/near.py) | credits routes that use only words the game sets itself, with table visits, event rooms and the last menu all close to the world map |
| [par.sh](credits-warp-2026-12-25/par.sh) | run several one-minute scripts side by side, never more than 6 emulators on the PC in total |
| [replay2.py](credits-warp-2026-12-25/replay2.py) | plays a recorded input list on a fresh emulator from the card. mode: all / nowarp (last confirm A left out) / notable (both table swaps left out) |
| [retry.py](credits-warp-2026-12-25/retry.py) | retry chance of the last step: word prepared by the robust route, saved at Moleville, power cycle with junk battery RAM, then the last swap at 64 wait phases. arg: part ... |

No description inside, mostly helpers (see the notes): `cred3.py`, `hop.py`.

## smrpg-hunt-swapleft
| File | What it does, in its own words |
|---|---|
| [pairs.py](smrpg-hunt-swapleft/pairs.py) | cheapest press counts: (first flag by an event hosted in an easy room) + (second flag by an event hosted there or in the final Keep entrance), both swaps in one menu ... |

No description inside, mostly helpers: `credsrch.py`, `srch2.py`.
