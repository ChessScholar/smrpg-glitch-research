# Early warps, Land's End, story skips by a cut save (JP 1.0)

State of Dec 27 2026. 
A hit has to be a real skip; practice mixes don't count as results.

## Result
**No human-viable early skip found.** The only early ways to Land's End or the Mines need the Reset between the two room bytes (3C0 and 3C1): one stopping point, 0.0026 ms, about 1 in 6,000 by hand (calculated).

| Warp | How | State |
|---|---|---|
| Land's End (room 13E) | Kero Sewers save (03E) over a Mushroom Kingdom inn save (1E5) | REAL, TOOL-ONLY 3/3. Instructions 10074/10075, 10085 in the TAS |
| Moleville Mines (room 110) | Mario's Pad save (010) over that Land's End save (13D) | REAL, TOOL-ONLY, instruction 10082 |
| Forest Maze, Mines with Geno | layered cuts in the 58:12.6 TAS (instructions 9109, 8906, 10097, 8916, 8915) | REAL, TOOL-ONLY, `../tas/` |
| New room + old position | at most 14 stopping points, 0.036 ms | calculated |

## Setups that hit easily but skip nothing
| Setup | Window | Odds | Signs on file select |
|---|---|---|---|
| Kero over Moleville: preset 004 (225 coins, throw away サイフ (Wallet)) saved over 011 (130 coins, throw away ハニーシロップ (Honey Syrup), ツヨクナール (Energizer), レッドヨッシーエキス (Red Essence)), totals 215,592 | 756 points, 1.94 ms | 9 of 9 rounds, 154 tries, 1 in 17. **Hit by hand on a console, 10 to 20 tries (HUMAN, 1 hit)** | LV 3 two stars = early, LV 2 two stars ドゥカティ = hit, LV 2 no stars キノケロ水路 = late |
| Early: 004 unchanged over 002 (free ふっかつドリンク (Pick Me Up), buy 2 キノコ (Mushroom) + 1 どくふせぎバッジ (Antidote Pin), sell 1 ふっかつドリンク, 181 coins), totals 215,466 | about 1.94 ms | 8 of 8 rounds, 96 tries, 1 in 12 | LV 1 = early, LV 2 キノコ城 = hit |
No disproof run. Camera and box height don't matter.

## Dead ends
- Kero Sewers pipe to room 401: sealed pit, 4.5 units short. DEAD ([notes](kero-sewers-pipe-dead-end.md)).
- Mixes of presets 000 to 012: no story bit that neither save has; no mix opens a door, scene or map path past the Forest Maze (code reading and sums).
- 41 split rooms: 194 of 864 preset pairs put Mario on a floor, none starts the ending, none better than the known ones (FORCED loads).
- The Land's End split can't be widened: it is one byte.

## Open
- Mixes of later saves (013 on): was being searched when stopped.
- Land's End from map stop 39 or 45 leads to room 407, past the area (event 1565): needs those stops first.
- Star box next to the save block in Land's End, see `../dupes-and-party/README.md`.

## Files
- `split-rooms.txt`: every room a cut between 3C0 and 3C1 can give, with start spots
- Swap routes to the Factory and credits after a hit: `../save-cut/routes-after-a-hit.md`
- Working folders: `smrpg-hunt-kero`, `mess-around-2026-12-25`

