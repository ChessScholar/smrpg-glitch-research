# Running our own code (ACE), JP 1.0

State of Dec 27 2026. **PARKED. FORCED only, nothing REAL.** This is a good place for someone who knows the 65816 to help.

- The game can be made to run planted code through the endless Swap cursor, but only with bytes edited into memory (run twice, controls normal). The mechanism is in `notes-1.md`.
- The credits TAS is not ACE. It is save corruption plus memory corruption.
- NOT FOUND: a buttons-only source for the needed bytes, searched in 13 walked places, all 256 swap spots.
- DEAD: spots 235 and 236 through story flags (they hold screen graphics while the X menu is open), and the paper route of 6 swaps + 6 events.
- Not searched: the debug room (the credits TAS does reach it), places outside those 13, battle memory changing mid-fight, the X menu right after two rare callers of the copy routine (C0:07CB, C0:07FB).
- **Contradiction, not settled:** the log says the room table 7E:3000 reloads on every arrival from the world map (4 of 4). The Factory and credits routes need table swaps to survive map trips, and those are REAL. Test again before using either as a fact.

## Files
- `notes-1.md`: how the jump works and the first route (the route is DEAD, the mechanism stands)
- `notes-2.md`: the route tested in the game, open ideas
- `notes-3.md`: can normal play set the bytes, and how that was searched
- `notes-4.md`: why spots 235 and 236 don't hold script memory
- Log: `findings/ace.md`. Scripts: working folder `smrpg-hunt-ace`, see `scripts/README.md`
