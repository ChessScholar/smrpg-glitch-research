# Dupes, extra party members, Attack Scarf (JP 1.0)

State of Dec 27 2026. 
Old save = in the slot being saved over, gift not taken yet. New save = being played, gift taken.

## How a dupe works
Save before a gift, take the gift, save over the older file and press Reset during that save. The bag comes from the new save, the "gift taken" flag stays from the old one. Works where the bag and the flag are far apart in the save, so windows are wide. It is save corruption, not code running.

## Results, best first
| What | Window | Odds | Label | Disproof |
|---|---|---|---|---|
| Second Super Suit + Attack Scarf, Monstro Town, preset 030 | 2.52 ms (cuts B1 to 482) | 1 in 7 / 12 / 23 at 5 / 10 / 20 ms spread | REAL in emulators 3/3; **HUMAN, 1 hit on the original cartridge**, under 10 tries | none |
| Same with any bag, 216+ coins, 1 to 4 suits in a chain | 2.5 ms | 1 in 11, rounds took 6, 6, 9 tries | REAL in emulators 3/3, meant for HUMAN, no console | none |
| Second pair of Lazy Shells, Rose Town | 2.5 ms (B1-47F) | 223 of 2,491, 1 in 11 | FORCED start (edited bag), then 3/3 | none |
| Second Mallow, Mushroom Kingdom | 0.44 ms (3C5-471) | 48 of 3,000, 1 in 62 with equal box height; about 1 in 150 without | REAL in emulators 3/3, HUMAN by calculation | none |
| Two Marios in front | 0.85 ms, then 1.2 ms | 1 in 60 to 95 first Reset (estimate) | REAL, TOOL-ONLY 3/3 | **held 3/3** |
| Attack Scarf on Bowser | about 2 ms start file, needs Swap | | REAL, TOOL-ONLY 3/3 | none, DUE |
| Mario's Pad mix from two New Games | about 2 ms | 1 in 12 / 25 | REAL in emulators 3/3 | none, see `../by-hand/easy-marios-pad.md` |

## Worth it in a run?
Suit dupe costs 1:40 to 2:40 and saves 0:25 to 1:05 (estimate), so **no**. EXP Booster dupe: not worth it. Extra members don't save run time by themselves; double EXP is good for a TAS.

## Open leads
1. Disproof runs: Attack Scarf first, then Monstro Town, any-bag, second Mallow.
2. Lazy Shells from a normal save with Seed and Fertilizer got in play (not tried).
3. Two Marios route A (Peach as 6th): FORCED only.
4. IDEA, calculated: star box beside the save block in Land's End (107), 1.94 ms or more, +586 EXP. IDEA: Geno twice (event 2448, save byte 473), at most 0.37 ms and Bowyer again. IDEA: old save in front, new behind (keeps levels and gear, new room and story); in one playthrough only a refund.
5. IDEA, TOOL-ONLY: cut between bag and coins (9F-AF, about 0.04 ms).

## Dead or no use
- 41 split rooms: none better than the known ones (`../early-warps/`). FORCED: a box opened with 30 gear items is used up, item lost.
- Monstro Town save for Swap or story skips: DEAD, 0.08 ms at best (calculated).
- Map trip before the save: fixes the camera, not the timing. Same walk for both files 1 in 11, different walks 1 in 14.

## Files
- `monstro-town.md`: steps, outcomes, any-bag trade
- `two-marios.md`: status and odds; `two-marios-steps.md`: the steps
- `attack-scarf.md`: inputs, what else was tried
- `rewards.txt`: every gift and box near a save, with flag bytes
- Working folders: `smrpg-hunt-widewin`, `smrpg-monstro-routine`, `smrpg-hunt-dupes`, `smrpg-hunt-twomario`, `smrpg-disproof-twomario`, `smrpg-hunt-scarf`, `save-duplication-2026-12-26`

