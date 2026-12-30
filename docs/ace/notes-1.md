# Running our own code (ACE), JP 1.0 (notes, Dec 25 2026)

## Status
- FORCED, run twice: with the bytes and a test program planted in memory, a swap past the end of the party list rewrote the every-frame jump at 7E:0008 and the program in the item bag ran. Both controls did not. `scripts/t3.py`. Swap screen flag also poked.
- IDEA (paper): 6 spot-to-spot swaps, each followed by one event, set the 5 bytes without edits. Not played.
- The first attempt's "5 to 7 swaps" figure was computed with a bug: `mv.py` used numpy int32, so writes to $70A3 were dropped. Fixed (old copy `mv_int32bug.py`).

## How it works
- Spot S = 128 bytes at 7E:FA80 + 80h x S. Left cursor row S-1, right row S-3. Spots 203+ are BW-RAM 40:2000 + 80h x (S-203); spot 236 is story flags $7080-70FF.
- Needed: $7081 = 66h (party id whose stats write-back lands on 7E:0008) and $70A0-70A2 = `20 lo hi` (JSR). Swap spot 236 onto member 2, close the menu.
- Spots 171-178 are the table of each room's object bits (7E:3000). Swap other memory over it, run an event with object show/hide commands, and a bit lands where we chose. The table survived a room change 4 of 4 (`persist.py`, FORCED marker).

## The route, DEAD since (see `notes-2.md` and `notes-4.md`) (`sim.py 6620203001`, start flags cf 20 20 20 01, ends 66 20 20 30 01 = JSR $3020)
| Swap in room | spot -> | then event (started in room) | live memory it relies on |
|---|---|---|---|
| 066 Moleville outside | 203 -> 175 | 3190 (11C, mine cart area NPC) | 40:2038 = 1B0A |
| 045 Midas River | 207 -> 175 | 593 (10F entry, Punchinello area) | 40:2242 = 1B07 |
| 022 | 235 -> 172 | 575 (05E entry, Rose Town treasure house) | 40:303C = 1C10 |
| 042 Rose Way | 212 -> 172 | 455 (021 entry, Yo'ster Isle) | 40:24F6/FC/FE = 1B0C/0D/0E |
| 066 | 203 -> 175 | 3198 (11D NPC, mines) | 40:203A = 1B0B |
| 042 | 212 -> 172 | 2308 (064 entry, Booster Pass) | 40:24C8 = 1B0F |
All rooms and events are before Bowser joins, so the party can be 3 or fewer. Same route shape works from other start flag values (`greedy.py`).

## Not checked, cheapest first
1. Do the live words above have these values when a room is entered normally? They came from forced room loads of preset 15 (object memory). Proved wrong if one differs and no other room gives it.
2. Does each event still run its object command when you get there (one-time flags, branches), and can they be done in this order?
3. Landing: what is at I-RAM 3020 (room, party ids, seed) when the jump fires. Other targets: JSR $3000/$3400/$6000/$1003 (`sim.py 6620003401` etc.).
4. Swap screen unlock: the real Reset trick (TOOL-ONLY) with a flag value in the table of starts.
5. Play it, then design the payload. Also untested: id 67h (jump at 7E:000C) gives a second set of targets.

## Scripts
`mv.py` -> `early.py` -> `greedy.py` (exact, seconds) -> `sim.py` / `need.py`. `reach.py <events>` lists hosts. Use `.venv` python (numpy).

## Short version
- FORCED (JP 1.0, run twice, controls normal): a swap past the list moves story-flag bytes onto a party slot; closing the menu rewrites the jump at 7E:0008 and code in the item bag runs. Needs $7081=66, $70A0-A3 planted, program planted, swap flag poked. smrpg-hunt-ace/scripts/t3.py, preset JP_015.
- IDEA (paper, JP scripts decoded with US ROM, Dec 25): 6 swaps + 6 events before Bowser set those bytes with no edits (JSR $3020). Not played; relies on room object memory from forced loads and on events re-running. smrpg-hunt-ace/NOTES.md.
