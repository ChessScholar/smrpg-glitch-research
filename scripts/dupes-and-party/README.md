# Dupes and party changes: scripts

What came out: [docs/dupes-and-party/README.md](../../docs/dupes-and-party/README.md) and the full log [findings/mixed-saves-and-dupes.md](../../findings/mixed-saves-and-dupes.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [smrpg-hunt-widewin](smrpg-hunt-widewin/) | Second Super Suit in Monstro Town: window and odds |
| [smrpg-monstro-routine](smrpg-monstro-routine/) | The Monstro Town routine for a person, played as written |
| [smrpg-hunt-twomario](smrpg-hunt-twomario/) | Two Marios in one party, the three full runs |
| [smrpg-disproof-twomario](smrpg-disproof-twomario/) | Separate check of the two Marios |
| [smrpg-hunt-scarf](smrpg-hunt-scarf/) | Attack Scarf on Bowser |
| [save-duplication-2026-12-26](save-duplication-2026-12-26/) | What else a cut save can copy, second Mallow included |
| [smrpg-hunt-dupes](smrpg-hunt-dupes/) | Helper files the second Mallow test needs |
| [tower-double-join-2026-12-25](tower-double-join-2026-12-25/) | Party of 6 through the Booster Tower scene |
| [party-of-9-2026-12-25](party-of-9-2026-12-25/) | Predictions for a party of 9 and which saves could give it |
| [fake-member-2026-12-25](fake-member-2026-12-25/) | A party member that does not exist, made with the Swap cursor |
| [reward-twice-2026-12-25](reward-twice-2026-12-25/) | Can any reward be collected twice without a cut save |

## smrpg-hunt-widewin
Notes: [NOTES.md](smrpg-hunt-widewin/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/b3.py](smrpg-hunt-widewin/py/b3.py) | a careful player. map: hold Down+Left from the door straight into the hole (first frames of the press a bit uneven, run or walk). street: clean walk along the street |
| [py/b4.py](smrpg-hunt-widewin/py/b4.py) | out of the small room with Down+Left held early (during the black screen) until the save menu opens. kinds: map = after the world map trip, room = only in and out of the ... |
| [py/b6.py](smrpg-hunt-widewin/py/b6.py) | new guide steps: sloppy street walk, then into the small room, out with Down+Left held, save. is the file always the same? and is the second save of the NEW file needed? |
| [py/sw.py](smrpg-hunt-widewin/py/sw.py) | offline: a Monstro Town save written over every preset. Longest stretch where the cut can sit (bytes equal, so the sum stays put), by what the cut keeps |

No description inside, mostly helpers (see the notes): `py/trade.py`, `py/z1.py`.

## smrpg-monstro-routine
| File | What it does, in its own words |
|---|---|
| [py/chain2.py](smrpg-monstro-routine/py/chain2.py) | the routine exactly as written for the player (small room walk for both saves, no second save of the new file). chain2.py &lt;round> [slot 1 after a hit] [ids to sell ... |
| [py/rt2.py](smrpg-monstro-routine/py/rt2.py) | many arrival bags, same steps. nav paths are remembered so that each run is quick |

No description inside, mostly helpers: `py/edge.py`.

## smrpg-hunt-twomario
Notes: [NOTES.md](smrpg-hunt-twomario/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/five.py](smrpg-hunt-twomario/py/five.py) | side check, FORCED: size 5 with an all-zero list (what one exact Reset of a 5-member save over a New Game save would leave). Does it load as five Marios? also 7 members ... |
| [py/ko.py](smrpg-hunt-twomario/py/ko.py) | FORCED knockouts: edit HP of the two Marios at fight start, enemy party weak; then win with A mashing. arg = case |
| [py/mar6.py](smrpg-hunt-twomario/py/mar6.py) | FORCED: party edited, door flag 704C.6 set and Mario put on the door trigger; party HP kept full in the Bundt fight. Question: does Peach join as 6th and does the scene ... |
| [py/mar8.py](smrpg-hunt-twomario/py/mar8.py) | FORCED: edited party, patched ROM copy (event 630 jumps to the Peach scene 668), HP kept full. Does Peach join as number 6? |
| [py/partC.py](smrpg-hunt-twomario/py/partC.py) | after hit 1 (real Reset): Tower door check, scene, trade, N2 in slot 2; hit copied to slots 3,4,1. arg: n |
| [py/partD.py](smrpg-hunt-twomario/py/partD.py) | after hit 2 (real Reset): scene, inn, save, Reset, load (6th = Mario), Swap 5&lt;->6 and 2&lt;->5, walk to Booster Pass, touch an enemy, win, back to the inn, save ... |
| [py/plat.py](smrpg-hunt-twomario/py/plat.py) | Moleville inn, corner spot, Up held after a load: which box height (save byte 3D4) does each jump frame give? |
| [py/runs.py](smrpg-hunt-twomario/py/runs.py) | longest stretches where a late 5-member save N equals an early save O, inside 3C8..59C (cut must keep byte 59C old) |

No description inside, mostly helpers (see the notes): `py/fightlib.py`, `py/legs.py`.

## smrpg-disproof-twomario
Notes: [RESULT.md](smrpg-disproof-twomario/RESULT.md)

| File | What it does, in its own words |
|---|---|
| [py/replay.py](smrpg-disproof-twomario/py/replay.py) | plays a written-down button list from power-on in a new process: buttons and console Resets only, no save states, no memory writes |

No description inside, mostly helpers (see the notes): `py/cut.py`, `py/explore.py`, `py/legs.py`, `py/seek.py`.

## smrpg-hunt-scarf
Notes: [NOTES.md](smrpg-hunt-scarf/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [run/py/full.py](smrpg-hunt-scarf/run/py/full.py) | One full run from power-on. Card: slot 1 = Swap file made earlier by a real Reset (3 members, Bowser never joined), slot 2 = preset 031. |
| [run/py/p1.py](smrpg-hunt-scarf/run/py/p1.py) | from power-on: slot 1 = Swap file (hit_1, real Reset), slot 2 = preset 031. buttons + one real mid-frame Reset |
| [run/py/sv.py](smrpg-hunt-scarf/run/py/sv.py) | after a full run: walk into the Moleville inn, save over slot 1, power off, load. Buttons only from the end of run 3 |

No description inside, mostly helpers (see the notes): `run/py/cut.py`, `run/py/o1.py`, `run/py/o2.py`, `run/py/route.py`.

## save-duplication-2026-12-26
Notes: [NOTES.md](save-duplication-2026-12-26/NOTES.md)

No description inside (see the notes): `f2x.py`, `g1x.py`, `g4x.py`, `join.py`, `ls1.py`, `ls12.py`, `ls2.py`, `ls4.py`, `ma31.py`, `ma33.py`, `mal.lua`, `s5.lua`, `trav.py`, `w3x.py`.

## smrpg-hunt-dupes
No description inside: `py/items.py`, `py/ma22.py`, `py/ma24.py`, `py/ma27.py`, `py/rt1.py`.

## tower-double-join-2026-12-25
Notes: [NOTES.md](tower-double-join-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [cutf.py](tower-double-join-2026-12-25/cutf.py) | cutf.py cut : like a real mixed file (all bytes below the cut from 020, except room/position/705D.0/camera kept from 019) |
| [dj2.py](tower-double-join-2026-12-25/dj2.py) | FORCED file (hand-joined at cut CUT) + FORCED jump to the Tower map spot, then buttons only: does Bowser join again? dj2.py CUT(hex) OUTNAME [infile] |
| [dj3.py](tower-double-join-2026-12-25/dj3.py) | continue the second Bowser scene to its end, buttons only |
| [frefs.py](tower-double-join-2026-12-25/frefs.py) | every script command that reads or writes a flag: frefs.py 7063.5 7067.2 |
| [full.py](tower-double-join-2026-12-25/full.py) | buttons-only parts between the real Resets. full.py C RUN : hit1 card -> check at the Tower, scene, trade, N2 in slot 2, then spares of the hit. full.py D RUN : hit2 ... |
| [grp.py](tower-double-join-2026-12-25/grp.py) | widest run of cuts with one checksum, for "new" with a bigger party over "old" from before a join. Saves are presets, so bytes that depend on |
| [legB.py](tower-double-join-2026-12-25/legB.py) | from the O card: load slot 1 -> Tower scene -> back -> trade -> corner -> save slot 2 (N) -> reset |
| [legC.py](tower-double-join-2026-12-25/legC.py) | stage 2 preparation from a first hit. The hit file is made here by joining at CUT (same bytes as the real Reset gives); then buttons only. |
| [legD.py](tower-double-join-2026-12-25/legD.py) | the end of the route from a second hit (slot 1): scene -> inn -> save, power off, load -> Swap Bowser to place 6 -> save ... until no Bowser |
| [pres.py](tower-double-join-2026-12-25/pres.py) | all presence / trigger commands (F2, F3, F8) for given rooms |
| [route.py](tower-double-join-2026-12-25/route.py) | buttons-only walking parts in headless Snes9x. card in -> card out |
| [six.py](tower-double-join-2026-12-25/six.py) | FORCED file: size 6, saved list 0 4 3 2 2, at the Moleville inn. Then buttons only: Swap a Bowser into place 6, save, power off, load. Twice. |
| [stage.lua](tower-double-join-2026-12-25/stage.lua) | real tries from a card file until a hit. buttons and Resets only after the card is in. CARDF, OUTF, TG, LO, HI, SEED, LIM |
| [timecalc.py](tower-double-join-2026-12-25/timecalc.py) | time to reach Swap without Bowser by hand: 015 alone vs the Tower route. Reset gap g ~ N(m,sd), pad read phase u ~ U(0,16.64), t=g-u after the game reads A |
| [times.py](tower-double-join-2026-12-25/times.py) | how many frames do the by-hand parts take at least? (60.1 frames = 1 s) |
| [trade.py](tower-double-join-2026-12-25/trade.py) | is there a small Moleville shop trade that makes the reversed pair (after-Bowser over before-Bowser) fit for cuts 453-59C? |

No description inside, mostly helpers (see the notes): `d.lua`, `m3.py`, `mk.py`, `pr.py`, `sv.py`, `t4.py`.

## party-of-9-2026-12-25
Notes: [PREDICTIONS.md](party-of-9-2026-12-25/PREDICTIONS.md)

| File | What it does, in its own words |
|---|---|
| [band.py](party-of-9-2026-12-25/band.py) | FORCED party. Idle at the last menu of a fight, then win, once per 256-frame band of $3040. usage: band.py JP/US SAVE PARTY HI_FROM HI_TO [bonus keys e.g. '' L R] |
| [expmodel.py](party-of-9-2026-12-25/expmodel.py) | Offline model of the EXP code after a normal win (US C2:8EB8 -> C2:DC76-DD83, JP the same code 0C/0D lower). No emulator: works on byte copies of WRAM ($7E/$7F), I-RAM ... |
| [p9.py](party-of-9-2026-12-25/p9.py) | FORCED party size test. One headless Snes9x. usage: p9.py JP/US menu/fight SAVE PARTY(digits) [wait_until_frame_count] Party is edited in I-RAM $3032-; fights also set ... |
| [pairs9.py](party-of-9-2026-12-25/pairs9.py) | save pairs whose OLD file is from before a join and whose NEW file already has the member. offline only |
| [sv3.py](party-of-9-2026-12-25/sv3.py) | FORCED party, then buttons only: save on the block, console reset, load. All in this emulator's own memory. usage: sv3.py TAG SAVE PARTY |

No description inside, mostly helpers (see the notes): `predict.py`, `sweep.py`.

## fake-member-2026-12-25
Notes: [SWAP_CURSOR_STORY_FLAGS.md](fake-member-2026-12-25/SWAP_CURSOR_STORY_FLAGS.md), [result/FAKE_MEMBER_RESULT.md](fake-member-2026-12-25/result/FAKE_MEMBER_RESULT.md)

| File | What it does, in its own words |
|---|---|
| [result/back.py](fake-member-2026-12-25/result/back.py) | BUTTONS ONLY: after the win, leave Booster Pass, back to the Moleville inn block, save, power cycle, load, compare |
| [result/gofight2.py](fake-member-2026-12-25/result/gofight2.py) | BUTTONS ONLY: explore from the fake-member state until a battle starts; keeps the full input log |
| [result/mkcard.py](fake-member-2026-12-25/result/mkcard.py) | saves 015 and 016 made with buttons at the Moleville inn block at different waits; join new[0:c]+old[c:] where the old checksum still holds (what the mid-save reset ... |
| [result/n103.py](fake-member-2026-12-25/result/n103.py) | FORCED: party list 00 67 00, then the inn. Watch the interrupt jump at 7E:000C, the CPU and the room |
| [result/sl4.py](fake-member-2026-12-25/result/sl4.py) | buttons: save at the block with the fake member, power cycle, load, compare; then sleep again after the reload |
| [result/step1.py](fake-member-2026-12-25/result/step1.py) | FORCED: party list poked, then menu open/close, then a night at the inn (buttons) |
| [result/step2c.py](fake-member-2026-12-25/result/step2c.py) | FORCED: replay save 13's recorded walk into a fight, poke the party list just before it loads, win by pressing A |
| [result/step3.py](fake-member-2026-12-25/result/step3.py) | BUTTONS ONLY from the card: swap 1 (lowest member &lt;> spot 175), swap 2 (middle member &lt;> spot 14), night at the inn |
| [result/win2.py](fake-member-2026-12-25/result/win2.py) | BUTTONS ONLY: same fight, random press rhythm; give up early once the last-slot Mario drops under 15 HP; want a win with a safe HP value |

## reward-twice-2026-12-25
Notes: [NOTES.md](reward-twice-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [act.py](reward-twice-2026-12-25/act.py) | movement scripts (standalone and inside event commands): every command that switches an object (F2, F4) or its trigger (F3, F6) back on for good |
| [eng.py](reward-twice-2026-12-25/eng.py) | objects whose script switches off its own trigger (F7, or shared box scripts 32, 33, 34) or removes itself (F5): what type is the object? |
| [fl.py](reward-twice-2026-12-25/fl.py) | who sets, clears or tests a flag. usage: fl.py 7059.1 ... |
| [into.py](reward-twice-2026-12-25/into.py) | every way into a room: exits and script warps. usage: into.py 10 |
| [perm.py](reward-twice-2026-12-25/perm.py) | for each event: rooms + object slots that run it, and every script that switches those objects or their triggers back on |
| [t3.py](reward-twice-2026-12-25/t3.py) | FORCED position: hit the event 1546 box in L137 (save 028), leave by the exit, come back, hit it again. usage: t3.py TAG |
| [wb.py](reward-twice-2026-12-25/wb.py) | who writes or reads a byte variable $70A0+n. usage: wb.py 12 (hex n) |
| [wr.py](reward-twice-2026-12-25/wr.py) | who writes / reads a word variable $7000+2n in event scripts. usage: wr.py 12 [13 ..] (hex n) |

