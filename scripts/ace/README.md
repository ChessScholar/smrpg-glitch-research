# Running our own code: scripts

What came out: [docs/ace/README.md](../../docs/ace/README.md) and the full log [findings/ace.md](../../findings/ace.md). How to run these: [../README.md](../README.md).

The FORCED demonstration, and the search for bytes that buttons can set. `replan/` is the second attempt.

| File | What it does, in its own words |
|---|---|
| [best.py](smrpg-hunt-ace/best.py) | best-first walk (buttons only) toward a pixel position until the room changes |
| [mv.py](smrpg-hunt-ace/mv.py) | all moves (source block from any room, event with object commands) that touch the parked blocks' five key bytes. numpy, all rooms, all events |
| [replan/area.py](smrpg-hunt-ace/replan/area.py) | same search, but the swap room and the event room must be joined by doors (the world map reloads the table) |
| [replan/bfs.py](smrpg-hunt-ace/replan/bfs.py) | Exhaustive version of back.py for spot 236, early window only. Moves = table writes (out/early.pkl) plus the game's |
| [replan/both.py](smrpg-hunt-ace/replan/both.py) | every spot in every forced-load room dump: id 66h with a jump at +20h, or id 67h with a jump at +10h |
| [replan/bt.py](smrpg-hunt-ace/replan/bt.py) | Spot 235 is only given a copy of script memory at battle start (C0:094F). Does that copy survive until the field menu? |
| [replan/direct_blocks.py](smrpg-hunt-ace/replan/direct_blocks.py) | is there a block the cursor can reach that already has party id 66h and a jump at +20h? (swap it straight onto member 2) |
| [replan/early.py](smrpg-hunt-ace/replan/early.py) | Disproof test for the paper route: keep only moves whose swap room AND event are reachable before Bowser joins |
| [replan/greedy.py](smrpg-hunt-ace/replan/greedy.py) | Exact and instant version of the search. Working backwards, each move only removes bits that still need to be right, |
| [replan/live.py](smrpg-hunt-ace/replan/live.py) | route search using only script lines that control flow can reach, and table blocks measured after walking in |
| [replan/mv.py](smrpg-hunt-ace/replan/mv.py) | all moves (source block from any room, event with object commands) that touch the parked blocks' five key bytes. numpy, all rooms, all events |
| [replan/mv_int32bug.py](smrpg-hunt-ace/replan/mv_int32bug.py) | all moves (source block from any room, event with object commands) that touch the parked blocks' five key bytes. numpy, all rooms, all events |
| [replan/need.py](smrpg-hunt-ace/replan/need.py) | for one replayed route: which live memory words each swap depends on |
| [replan/persist.py](smrpg-hunt-ace/replan/persist.py) | does a changed entry of the room object table (7E:3000) survive a normal room change? (FORCED marker, buttons to walk) |
| [replan/reach.py](smrpg-hunt-ace/replan/reach.py) | who can start each event of the paper route, and what gates the object command inside it |
| [replan/s235.py](smrpg-hunt-ace/replan/s235.py) | what is really in spot 235 (7F:7000) while the swap screen is open, and where live $7000-707F is copied |
| [replan/sim.py](smrpg-hunt-ace/replan/sim.py) | replay a found route on paper with the whole table and every object command of each event (catches side writes) |
| [replan/t3.py](smrpg-hunt-ace/replan/t3.py) | FORCED: parked-flag block S carries id 66h + 4 jump bytes; buttons do the swap; payload in the item bag |
| [replan/t67.py](smrpg-hunt-ace/replan/t67.py) | FORCED: party id 67h read from script memory ($7001) and a jump in $7010-13, set in BW-RAM before the menu opens. |
| [replan/t67b.py](smrpg-hunt-ace/replan/t67b.py) | same test with the two values written into the spot itself (7F:7000), to learn whether id 67h works at all |
| [replan/writers.py](smrpg-hunt-ace/replan/writers.py) | every script command (events, action scripts, queues inside events) on JP 1.0 that writes byte $7001, $7010 or $7020 |

No description inside, mostly helpers: `dumpw.py`, `marker.py`, `play.py`, `probe.py`, `reach_blocks.py`, `replan/back.py`, `replan/np.py`, `replan/plan4.py`, `replan/sw.py`.
