# Closed ideas: Swap without cutting a save (JP 1.0)

Answers: was this tried, how was it closed, what reopens it. "Code" = read in the ROM. Full entries: `findings/swap-without-reset.md`.

## The menu
| Idea | Closed by |
|---|---|
| Stale menu list or cursor showing Swap | DEAD, code + test. Every opening refills list and cursor (C3:1575). 67,000 frames without an error. Coming back from the World Map or Beetle Mania skips the refill but changes nothing |
| Opening the screen from a script | DEAD. Fixed numbers; only tutorial 2 (event 1331) shows it |
| X on the world map | DEAD, code. The map loop C3:7E52-7E7D never reads X |
| Endless cursors in other menus | NOT FOUND, byte scan of C1-C3, not a proof |
| Hidden code Down, Up, Right, Left, Select, Start, Select, Start, B in the X menu | REAL, HUMAN, already public. Replays the tutorial, no use: plays only A and B and blocks your buttons |
| Room number table 7E:3400 changing in a menu | DEAD, exact replay. It is put back |

## The flag
| Idea | Closed by |
|---|---|
| Another script setting $7062.2, by name or by number (274) | DEAD, code, all scripts. By number: 34-36, 288-291, 296 to about 430, 1-256, 511-518, 4-259, 24-29 |
| Movement scripts 286 and 819 | DEAD, code. 263 is the most they reach |
| Object list, saved-movement list or script loops growing into the flag | DEAD, code. Spawn refuses index 35 or more (C0:932C); the movement list needs 21 objects under script control, most seen 2 |
| Commands F4-F7 with a bad object number | DEAD. They only reach 40:2D20-2EC5 and 40:3D80-3DB7 |
| A second script changing $7000 between working out a number and using it | DEAD, code. No pause between commands (C0:3E93) |
| Block copies landing on the live flags | NOT FOUND in C0-C3; 13 block moves into bank 40 closed |
| Fights changing the parked flags | NOT FOUND. All 256 packs, about 502,000 frames; the 20 fights that never end were read: none writes flags, coins or stats. No code can write 7F:7062 |
| Fights that skip parking the flags | DEAD, code |
| Mine cart ride | 3 full rides (FORCED start): nothing |
| Debug room 0, events 3355, 3363, 3372 | closed by code, object number of 3363 not followed |
| Controller 2, opposite directions | DEAD, memory compared |

## The party
| Idea | Closed by |
|---|---|
| Skipping Mallow | DEAD, code. Bandit's Way needs $7065.4 and $706D.4 from event 332, which needs his join |
| Jumping over Geno's trigger | DEAD. Trigger 56 px tall, jump peak 45 px, one tile wide |
| Slipping past while triggers are off (fade, room change, X menu) | DEAD, code + 135 runs around the trigger, 114 at the warp |
| Corner walls in 232 | DEAD for 321 spots x 8 directions x walk, run, jump |
| Carrying speed or a jump in from room 230 | DEAD for 315 arrivals |
| Closed path on the world map | DEAD, code. Flags checked at every move |
| Inn event 273 as a warp to Moleville | DEAD, code. $705E.3 only from Moleville's own innkeeper |
| Kero Sewers pipe to Land's End (room 401) | DEAD end. 4.5 units short; 362 timed arrivals, 981 random tries. Reopen if something adds height |
| Bowser not joining, or leaving; party below 4 later | DEAD, code, see `../save-cut/ruled-out.md` |
| Peach joining twice at Marrymore by talking | weak DEAD, 3,328 moves, no positive control |
| Super Star party swap | known Ability Swap, not a new way into the Swap screen |

## Small finds on the way
- REAL, HUMAN, no separate check: losing a wrong-portrait fight in Booster Tower (room 195) is not a Game Over, 5 of 5 from preset 017. No use.
- FORCED start: running from the beanstalk guard (rooms 379, 380, event 3681) counts as beating him, 3 of 3 each. In the fight B, Down, B. Missing: the same from a normal save.
- Geno's skip pays off (FORCED): placed past the trigger, Moleville is reachable with Mario + Mallow.

