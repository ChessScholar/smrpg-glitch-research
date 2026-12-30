# Setups compared: window, odds, status (JP 1.0)

Answers: which setups exist, how wide each window is, how sure it is, which step list is the newest.
Windows are measured cuts in BizHawk; milliseconds are calculated from them unless marked. "After A" = after the game reads the A press that confirms the save.
"Resets by script" = the emulator aimed the Reset, so the runs prove the setup and not the odds.

## Setups that open Swap with no Bowser in the party
| Setup | Cuts | Window | After A | Odds by hand | Hit shows | Label | Steps |
|---|---|---|---|---|---|---|---|
| **015 alone, save file read every 3 tries** | 144, then 804 for the second Reset | 0.37 ms, then 2.06 ms | 29.2-29.6 ms, then 25.9-28.0 ms | 93 tries on average at 10 ms (70 of 70 rounds), 57 at 5 ms, 141 at 20 ms | read from the save file | REAL in Snes9x, HUMAN by random timing. Needs a flash cart whose save file can be read. No separate disproof run | `steps-read-the-save-file.md` |
| **015 alone, Moleville inn corner** | 125 (3C7-443) | 0.32 ms | 29.26-29.58 ms | 1 in 111 (measured, 25 in 2,775) with one timed jump and equal heights; other rates below | after loading: 823 coins + いれかえ | REAL, TOOL-ONLY so far (3 of 3 from power-on, Resets by script). No separate disproof run | `steps-015-alone.md` |
| **Same saves at Mario's Pad** | 125 | 0.32 ms | same | 1 in 190 (calculated) | same | 3 of 3 from power-on, hits on tries 5, 5 and 17, Resets by script. No separate disproof run | `steps-015-alone.md` |
| **012 and 016** | 48 (3C7-3F6) with equal jump heights, 14 without | 0.124 ms | 29.24-29.36 ms | 1 in 252 to 294 (calculated); 7 hits in 1,723 random tries at mixed spreads | **on file select: LV 4 with 3 stars** | REAL, TOOL-ONLY so far (3 of 3 whole runs, hits on tries 11, 4 and 1). No separate disproof run | not kept: 015 alone is better. Tests: `scripts/by-hand/earlier-start-012-2026-12-25` |
| 012 over 016, 1 Mid Mushroom (スーパーキノコ) thrown away in 016 | 48 | 0.124 ms | | same as above | on file select | Checked by summing edited save data (Dec 26): still 48, not the 125 written earlier. Never run with a real Reset | `../save-cut/pair-search.md` |
| **New Game, timed jump** | 125 | 0.32 ms | 29.26-29.58 ms | 1 in 190 to 350 (calculated) | after loading: coins + いれかえ | REAL for the Reset step only, TOOL-ONLY so far (3 of 3 rounds, tries 1, 16 and 1). One playthrough. No separate disproof run | `steps-new-game.md` |
| **New Game, no timed jump** | 125 when heights match (92 of 324 pairs, 0.28), else 14 | 0.32 ms | same | 1 in 260 (calculated; 1 in 207 with a timed jump by the same sum) | same | REAL for the Reset step only, TOOL-ONLY so far (3 of 3 rounds, tries 5, 9 and 10). One playthrough. No separate disproof run | `steps-new-game.md` |
| 012 alone, playing on to Bowser | 48 | 0.124 ms | 29.2-29.4 ms | as 012 and 016 | on file select | Reset step REAL, TOOL-ONLY so far. The play from 012 to Bowser was not done; needs a trade worked out for that run | not written up |
| Tower route (party of 6, no memory trick) | 330, then 469 | 0.85 ms, then 1.2 ms | 29.62-30.46, then 29.26-30.46 ms | 1 in 95, then 1 in 64, about 159 tries (measured by script) | Tower door closed | Both Resets and the party of 6: 4 full runs. Without Bowser: one full run, NOT REAL YET | `dropped-setups.md` |
| 015 over 016 | 57 (40B-443) plain; 58 (Version A); 125 (Version B) | 0.14; 0.15; 0.32 ms | 29.26-29.58 ms (B) | 1 in 400 to 700 (A), 1 in 200 to 400 (B), calculated | カエルコイン 13 + いれかえ | Plain: REAL, TOOL-ONLY, held a disproof check. A and B: NOT REAL YET, one hit each. Dropped in favour of 015 alone | `dropped-setups.md` |
| 001 or 009 over a never-used slot | 1 | about 2.5 us | | DEAD by hand | | REAL, TOOL-ONLY | `../save-cut/pairs-and-windows.md` |

## Wide windows without Swap (they prove a cut by hand, they are not the goal)
| Setup | Cuts | Window | After A | Odds by hand | Hit shows | Label | Steps |
|---|---|---|---|---|---|---|---|
| **015 over 012** | 769 | 1.9 ms | 27.3-29.3 ms | 1 in 15 to 50 (calculated) | file select: LV 5, 2 stars | **HUMAN, 1 hit, not 3 in a row** (real console, flash cart). Emulator: REAL, JP 1.0 + US, 3 of 3 each. No separate disproof run | `steps-015-over-012-proof.md` |
| Easy Mario's Pad mix, two New Games | | about 2 ms | about 36 ms from A to Reset aimed | 1 in 12 (147 of 1,800, 10 ms spread) to 1 in 25 (56 of 1,400, 20 ms) | file select: name and place don't belong together | REAL in emulators, meant for HUMAN, 3 of 3 rounds (tries 1, 8, 8). No disproof run | `easy-marios-pad.md` |
| Second Super Suit, Monstro Town | cuts B1-482 | 2.52 ms | | 1 in 7 / 12 / 23 at 5 / 10 / 20 ms spread | after loading: 515 coins and the gifts again | **HUMAN, 1 hit on an original cartridge** . No disproof run | `../dupes-and-party/README.md` |
| Kero Sewers over Moleville / over Mushroom Kingdom | 756 | 1.94 ms | 36 ms from A to Reset | 1 in 17 / 1 in 12 in full rounds | file select | REAL in BizHawk; the Moleville one **HUMAN, 1 hit** (flash cart, Dec 27, 10 to 20 tries). Not a skip | `../early-warps/README.md` |

## Measured hit rates (script with human-like timing, not a HUMAN result)
| Test | Result |
|---|---|
| 015 alone, 22,560 random Resets over 188 random jumps, 10 ms spread, aim 37.7 ms | 79 hits. Steady jump 1 in 242 (95% range 179 to 364), loose jump 1 in 352 (232 to 642). About 1 hit per 42 to 61 erased slots |
| Same test, out of 100 tries | about 41 too early, 17 erased, 41 too late. "Count your erased slots, not your tries." |
| Corner routine, jumps on the music beat with 25 ms spread, Resets with 10 ms spread | 40 hits in 7,495, 1 in 187. Heights matched in 45% of tries: 1 in 99 with equal heights, 1 in 690 without |
| Same 40 hits, other results | 3,117 too early, 3,076 too late, 1,262 empty slots |
| Tower test, same jump luck for all | 015 alone 1 in 207, Tower first Reset 1 in 95, second 1 in 64. Raw counts 33 of 7,849, 99 of 7,759, 64 of 4,083 |
| First random test of the corner routine | 1 hit in 75 tries |

Steady = B within about 0.03 s of the right moment, loose = within about 0.08 s. The finger model is a guess.

## Time to a hit (estimates)
- One try including fixing slot 1: about 33 s for 012 and 016, about 49 s for 015 alone. Average time to a hit 2.5 to 3.7 hours against 2.6 hours.
- A later model gives 132 minutes for 015 alone with a 2-frame jump spread and 10 ms gap spread, 76 with a 1-frame jump spread. Tower route about 125 against about 130 minutes.

## Contradictions, newest first
- 012 and 016 window: 29.24-29.36 ms is right, 29.26-29.38 ms is the older number.
- Tower route: 1 in 95 and 1 in 64 (measured) replace 1 in 71 and 1 in 53 (calculated).
- Reset number of the 015-alone window: 10081-10205 (log) and 10083-10207 (older notes). Both are 125 in a row. The number depends on the inputs before it.

**Two Resets, 015 over 016** (first 0.37 ms, second 2.07 ms, no jump timing) worked once: `../save-cut/worked-once.md`.
