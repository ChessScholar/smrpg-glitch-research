# General glitch ideas: closed and open (JP 1.0, US where noted)

Answers: was this tried. Full entries with inputs: search `findings/` for the word in the first column.

## Closed
| Idea | State and reason |
|---|---|
| Stale $7043 / $7044 across rooms | DEAD, every room change clears them |
| Forest Maze selector ($7045, $7046, $70AC, event 2410-2416) | DEAD, every way in sets it first. Leftover .2-.4 is FORCED, late game, low payoff |
| Factory lugnut fall 2360; Bowser's Keep door skip 454 | DEAD as skips |
| Bandit's Way 48 px platform; L416, L57, L112, L192 | DEAD or not gated |
| X menu during a jump for height | DEAD, freezes and resumes the arc |
| Exit and event on the same tile | DEAD, code + 1,890 timings per ROM. 24 exits in 20 rooms |
| Skipping a trigger while a timer script runs | DEAD as a skip, 0 to 2 frames free |
| Super Star that never ends | FORCED. Star lasts 600 frames, nearest healer 608 plus doors |
| World map "previous location" $70DE | No useful skip. Land's End version needs the area played once |
| Game Over leftovers | none useful in 54 saves. EXP is kept on purpose. Continue can't load another file |
| Item, gear, coin copies through Game Over | DEAD |
| Item copies by opening the menu during a script | logged DEAD, **too strong**: the test watched $2000-$31FF, items live at 7F:F882 |
| Leaving a room in the grace time after fleeing | logged DEAD, **too strong**: only rooms 76 and 263 |
| Timer or background script carrying a warp into the next room | DEAD (code), rests on a flag meaning from Lazy Shell's table |
| Key item overflow, also through battle command $BD (Croco 1) | DEAD. Most key items possible 14, list holds 15; it can only lower a byte |
| 28 rewards without a "given" flag; events 1169, 3479, 2630 | DEAD in normal play. A cut save can bring them back, see `../dupes-and-party/` |
| Empty Frog Coin shop; bonus screen cursor; selling key items; levels past 30 | DEAD, code |
| Midas River payout event 1873 | HELD, its NPC never answered (189 spots) |
| Yo'ster numbers with cookie talks | DEAD, code; talks 931 and 3600 not traced |
| L324, L182, L153 clips | HELD in one 600 s search each |
| Kero room 301 pillar with a carried Super Star | drop: only leads to the sealed pit in room 401, [notes](../early-warps/kero-sewers-pipe-dead-end.md) |
| Marrymore Inn 621/622, Pipe Vault L125/L129, L95 | drop: read on JP, no fight, warp out or saved flag |

## Random button tool (fuzzer)
Finds the known FP wrap and the page 2 FP cost by itself; 0 false alarms in about 1.5 million frames. No new hit: pause menu about 15.5 million frames, battle menus about 11.3 million. Not a proof. Shops never searched; Snes9x only, so repeat any hit in BizHawk.

## Open, IDEA, untested
- Booster Tower ledges L35 (three exits above ledges, lowest 64 px, jump about 45) and L199 (chests only). From a computer-made list, not a test.
- 26 of 79 warps that skip an entrance event: all used by the game itself, low chance.
- From the first list of 15: #9 third script takes slot 2 (C0:B8D6), #10 star order copy ($0810, C2:DC69), #11 Marrymore Chapel L153 timer slots, #12 fight command 49 (C0:45D8), #13 return point (C0:5440), #14 loop counter (C0:5474); the last two look like cut-short scenes at most. From round 2: ideas 13 and 15.
- Game Over junk: save 11 ($700C, $70A6) and save 29 ($7040-$709F after a won fight).
- A key item given with a full key item list: what the "bag full" code does is unknown.
- Level-ups from a star run giving another character's numbers (seen in presets 024 on).

## Mistakes found in older notes
Some notes may still have the wrong version.
- Items have 30 slots (not 29). Key items start at $7F:F8A0 with 15 slots (not $7F:F89F, 16).
- The star timer does count during a room-entry script.
- Floor trigger height: 16 px per unit plus a half-unit bit, extra height 8 px per unit.
- The key item routine C2:BC79 is only called by Croco 1. 7E:0925 is the party size in the Swap screen.
- The $BD command is reachable with 3 members after a real Reset.
