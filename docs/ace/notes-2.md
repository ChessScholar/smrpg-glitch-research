# ACE route tested in the game, JP 1.0 (Dec 25 2026)

## Result
The buttons-only route (room-table swap, then an event sets flag bits) does not survive play. No replacement found.
The FORCED jump (NOTES.md, scripts/t3.py) still stands.

## What was checked (Snes9x, walking from save 015, unlock flag $3062 bit 2 poked)
- Memory values: match when walked in (06C, 042, 045). "Room 066" in the old route is really 06C.
- Room 045 (waterfall): the X menu never opened (165 tries in 045, 65 in 046/047). Old step 2 impossible.
- Events 3183, 2813, 3190, 593 run no object command: the old check counted lines after an unconditional jump.
  3183 tried in play after a real swap: flags unchanged. The other three: script jumps only.
- The room table 7E:3000 is reloaded on every world map -> place entry (marker lost 4 of 4; scripts/marker.py).
  Room to room by doors it survives (persist.py). So swap and event must be joined by doors.
- $70A0 (the jump opcode byte, 20 at start) changes: mole's mine ride pay -> 01, Booster Pass -> 80, Pipe Vault -> 01.
- With swap and event joined by doors (replan/scripts/area.py): $7081=66 alone is 2 bits short.
  Searched: 120 rooms' blocks (forced loads + 13 walked), 27 events that run object commands, before Bowser.
  Not searched: areas joined only by NPC or cutscene warps, events after Bowser joins, debug room 3090.
- No block in 508 forced-load rooms already has id 66h plus a jump at +20h (replan/scripts/direct_blocks.py).

## Traps for next time
- acc.shows() ignores control flow. Use replan/scripts/live.py (follows jumps, tests saved flags).
- replan/out holds the pickles; replan/scripts/paths.py G is the game folder.

## Open ideas, ranked (none tested)
1. A block in cursor reach whose bytes are chosen by play (byte 1 = 66h, +20h = jump). Then no events needed.
2. Other party ids write back to other places (67h -> 7E:000C): more targets, maybe fewer bits.
3. Aim: JSR $4219 runs controller 1's high byte (paper). $3011 copies it, but no route there was found.
   JSR $0003 (the cheapest aim) is useless: 7E:0003 holds 00 = BRK.

## Next check (idea 1 and 2; NOT started)
- Question: can a block the swap cursor reaches hold 66h at byte 1 and a jump at +20h, both chosen by playing?
  Cover item bag, equipment, coins, stats, map and menu state, other party ids' write-back places, and debug room 3090.
- Proved wrong if no reachable block can hold both. If one can, test it FORCED once and report before playing more.
- Reach: spot S = 7E:FA80 + 80h x S, cursor is one byte, so about 7E:FA80 to 7F:7B7F. From address math only: the live
  item bag (7F:F882) is outside it, so only a copy of it could count. Copies not searched.
- Where to look: spots 203+ copy BW-RAM 40:2000 up; I-RAM 490-6FF shows at 7F:7440 (spots 243-248).
- Tools: scripts/dumpw.py (menu memory in 13 walked-in places, out/walkdumps.pkl). Change one choice, diff the dumps.
  replan/scripts/direct_blocks.py found no fixed block in 508 forced-load rooms, so only changeable bytes are left.

## Short version
- DEAD (JP 1.0, play + code, Dec 25): own code by swapping the room table and running events. The table reloads from the world map (4 of 4), the waterfall room has no menu, and 4 events never run the counted lines. With swap and event joined by doors $7081=66 is 2 bits short (120 rooms, 27 events). smrpg-hunt-ace\NOTES-2.md, save 015.
- FORCED (JP 1.0): the swap-past-the-list jump into planted code still works (scripts\t3.py, preset JP_015). A way to set its bytes with buttons was not found in the room-table route.
