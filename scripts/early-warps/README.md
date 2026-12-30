# Early warps: scripts

What came out: [docs/early-warps/README.md](../../docs/early-warps/README.md) and the full log [findings/mixed-saves-and-dupes.md](../../findings/mixed-saves-and-dupes.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [smrpg-hunt-kero](smrpg-hunt-kero/) | The Kero Sewers cut save that a person can hit |
| [mess-around-2026-12-25](mess-around-2026-12-25/) | Mixed room numbers, leftover memory after a Reset |
| [prev-location-2026-12-24](prev-location-2026-12-24/) | World map "previous location" byte |

## smrpg-hunt-kero
Notes: [NOTES.md](smrpg-hunt-kero/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [loop.sh](smrpg-hunt-kero/loop.sh) | loop.sh dir seedA seedB : plays rounds in pieces of about 40 s until each has a hit |
| [loopE.sh](smrpg-hunt-kero/loopE.sh) | loop.sh dir seedA seedB : plays rounds in pieces of about 40 s until each has a hit |
| [rE.lua](smrpg-hunt-kero/rE.lua) | one round from power-on, no save states. globals keep the round going over several commands |

No description inside, mostly helpers (see the notes): `elib.lua`, `lookE.lua`, `oddsE.lua`, `sweepE.lua`.

## mess-around-2026-12-25
Notes: [NOTES.md](mess-around-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [hiread.py](mess-around-2026-12-25/hiread.py) | scripts that touch $7120-$71FF (survives Reset + load) |
| [junk.py](mess-around-2026-12-25/junk.py) | junk.py : what survives a console Reset and changes the next game? Fill the memory a Reset leaves alone (WRAM 7E:1D00+, 7F, BW-RAM 40:2000+) with junk, press Reset ... |
| [junknew.py](mess-around-2026-12-25/junknew.py) | New Game after a Reset over junk memory: same button script over zero, FF and random leftovers. |
| [matrix.py](mess-around-2026-12-25/matrix.py) | matrix.py w k part : every save room as new save (low byte) x every save room as old save (high byte and position). |
| [near.py](mess-around-2026-12-25/near.py) | near.py : split rooms again, with Mario saved a little left, right, above or below in the old file (he can hit the block from any side). |
| [playmix.py](mess-around-2026-12-25/playmix.py) | playmix.py w seconds seed : random play in random mixed files. Logs any frame where the Swap bit turns on without Bowser, the party list changes oddly, or the game stops ... |
| [sizes.py](mess-around-2026-12-25/sizes.py) | sizes.py : nonsense party sizes and member numbers in a save file (FORCED). Same buttons for every value, compare with the normal file. |
| [split.py](mess-around-2026-12-25/split.py) | split.py : room number with the low byte of the new save's room and the high byte of the old save's room (cut 3C1). |
| [splitc.py](mess-around-2026-12-25/splitc.py) | split.py : room number with the low byte of the new save's room and the high byte of the old save's room (cut 3C1). |

## prev-location-2026-12-24
| File | What it does, in its own words |
|---|---|
| [go.py](prev-location-2026-12-24/go.py) | FORCED: HP 1 and defense 0 poked before the fight so it is lost. Does 7E:09F0 survive Game Over + Continue? |
| [reent.py](prev-location-2026-12-24/reent.py) | state 28 (saved in Land's End L137): walk out to the map with buttons, press A without moving. val poked into 09F0 (-1 = no poke) |
| [sent.py](prev-location-2026-12-24/sent.py) | buttons only after the poke: 7E:09F0=A5, random play from every save state, report any change + coverage |

No description inside, mostly helpers: `dump.py`.
