# TAS movies: scripts

What came out: [docs/tas/README.md](../../docs/tas/README.md) and the full log [findings/tas.md](../../findings/tas.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [smrpg-factory-tas](smrpg-factory-tas/) | Smithy's Factory movies: building blocks, movie writer, tests with other save memory |
| [smrpg-anycart-tas](smrpg-anycart-tas/) | Credits movies that need no blank slot |
| [smrpg-credits-tas](smrpg-credits-tas/) | First-fight simulation and the maker of the tile table `maps2.lua` |
| [smrpg-disproof-58min](smrpg-disproof-58min/) | Separate check of the 58:12.6 movie |

## smrpg-factory-tas
| File | What it does, in its own words |
|---|---|
| [ctl.lua](smrpg-factory-tas/ctl.lua) | control: same jump and same A press, but the save is allowed to finish; then power on, load it, same route |
| [fills.py](smrpg-factory-tas/fills.py) | for every one-value fill F of the never-used slot: is there a cut where the sum fits, and are the needed story marks on? |
| [force.lua](smrpg-factory-tas/force.lua) | FORCED: starting contents of slot 1 edited, everything else as in the movie. Which Reset instructions give a file that loads? |
| [g5.lua](smrpg-factory-tas/g5.lua) | power on with other contents: when does the game itself mark the four slots as empty? |
| [lib/ns.lua](smrpg-factory-tas/lib/ns.lua) | Factory skip without a post-Bowser save: walker and steps. Buttons only, unless a function says otherwise |
| [lib/tas.lua](smrpg-factory-tas/lib/tas.lua) | fast helpers for the second movie, on top of the recorder |
| [play.sh](smrpg-factory-tas/play.sh) | play.sh TAG : play the movie from power-on in its own emulator, own empty save folder, nothing pressing buttons |
| [r1.lua](smrpg-factory-tas/r1.lua) | replay ChessScholar's movie inputs from power-on, note every room change, save checkpoints |
| [repl.lua](smrpg-factory-tas/repl.lua) | polls io/cmd.lua, runs it, writes io/out.txt ; only touches this folder |
| [run.sh](smrpg-factory-tas/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |
| [t1.lua](smrpg-factory-tas/t1.lua) | FORCED: just before save 1, refill all four slots with other contents, then play the movie's own last part unchanged |
| [t2.lua](smrpg-factory-tas/t2.lua) | FORCED: which unmarked slots break the last part, and where it first leaves the route |
| [watch.lua](smrpg-factory-tas/watch.lua) | read-only watcher: never presses a button, only writes down what the movie does |
| [watch4.lua](smrpg-factory-tas/watch4.lua) | plays along with the movie. FILL sets the starting contents of the whole save chip at frame 0, before the game runs. Never presses a button, never writes later. |

No description inside, mostly helpers: `helpers.lua`, `lib/fb.lua`, `lib/kc.lua`.

## smrpg-anycart-tas
| File | What it does, in its own words |
|---|---|
| [mkany.py](smrpg-anycart-tas/mkany.py) | mkany.py OUT.bk2 KEY(r/P/none) FRAME LASTSEG TOTAL [PATCH...] : Reset press + ChessScholar's normal-saves movie up to the root of the chain + seg/ chain + idle frames |
| [play.sh](smrpg-anycart-tas/play.sh) | play.sh TAG : play the movie from power-on in its own emulator, own empty save folder, nothing pressing buttons |
| [r2/full.lua](smrpg-anycart-tas/r2/full.lua) | full.lua: both warps in one go from power-on, no save states, no memory writes after the card is put in. W = frames waited on the first screen, N1/N2 = Reset instructions |
| [rdr.lua](smrpg-anycart-tas/rdr.lua) | rdr.lua: who reads / writes BW-RAM offsets AD between S0 and TE (all mirrors) |
| [repl.lua](smrpg-anycart-tas/repl.lua) | polls io/cmd.lua, runs it, writes io/out.txt ; only touches this folder |
| [run.sh](smrpg-anycart-tas/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |
| [watch.lua](smrpg-anycart-tas/watch.lua) | read-only watcher: never presses a button, only writes down what the movie does |

No description inside, mostly helpers: `exit.lua`, `helpers.lua`, `mkbk2.py`, `play/r2.lua`, `r2/a6.lua`.

## smrpg-credits-tas
| File | What it does, in its own words |
|---|---|
| [py/mkfl.py](smrpg-credits-tas/py/mkfl.py) | floor heights of the rooms on the new route -> lib/maps2.lua (static ROM data), plus a text picture |

No description inside, mostly helpers: `py/f1sim.py`.

## smrpg-disproof-58min
Notes: [RESULT.md](smrpg-disproof-58min/RESULT.md)

| File | What it does, in its own words |
|---|---|
| [tools/anchor.py](smrpg-disproof-58min/tools/anchor.py) | writes a copy of the movie that starts from a given save memory; inputs untouched |
| [tools/mk.sh](smrpg-disproof-58min/tools/mk.sh) | mk.sh name fill/- movie stop |
| [tools/run.lua](smrpg-disproof-58min/tools/run.lua) | watcher only: never sets a button. CFG_* are written on top by mk.sh |
