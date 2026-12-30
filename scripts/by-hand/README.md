# Swap by hand: scripts

What came out: [docs/by-hand/README.md](../../docs/by-hand/README.md) and the full log [findings/by-hand.md](../../findings/by-hand.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [swap-read-save-file](swap-read-save-file/) | **Newest.** Random tries and whole rounds of 015 alone, with the save file read in between. `read_save.py` reads a copied save file and names the trade |
| [smrpg-batch-speed](smrpg-batch-speed/) | Odds of a setup by arithmetic instead of thousands of emulator tries. Matched all 5,764 logged tries |
| [corner-routine-015-alone](corner-routine-015-alone/) | 015 alone from the inn corner, whole rounds and hit rates |
| [marios-pad-015-alone](marios-pad-015-alone/) | The same saves at Mario's Pad |
| [swap-by-hand](swap-by-hand/) | First by-hand test with a model of human timing |
| [more-setups-2026-12-25](more-setups-2026-12-25/) | Is another routine faster? Music cue, camera, save order |
| [earlier-start-012-2026-12-25](earlier-start-012-2026-12-25/) | Starting from save 012 |
| [new-game-no-presets-2026-12-25](new-game-no-presets-2026-12-25/) | From a New Game without practice saves |
| [no-jump-timing-2026-12-25](no-jump-timing-2026-12-25/) | From a New Game without a timed jump |
| [moleville-012-015](moleville-012-015/) | 015 over 012, the wide window that was hit on a real console |

## swap-read-save-file
| File | What it does, in its own words |
|---|---|
| [read_save.py](swap-read-save-file/read_save.py) | read_save.py : reads copied save files (.srm). It never writes to them. python read_save.py START.srm checks the prepared card (height, camera, stopping points) python ... |
| [work/py/calc.py](swap-read-save-file/work/py/calc.py) | calc.py : expected tries. A = one Reset, hit only if height is 45. B = one Reset plus rescue: the save file is read afterwards, a landing with a wrong total gets a ... |
| [work/py/count.py](swap-read-save-file/work/py/count.py) | count.py LOGDIR : tries, hits and the other results per spread |
| [work/py/rescue.py](swap-read-save-file/work/py/rescue.py) | rescue.py CARD OUT GAPSD SEED SECONDS : 2nd Reset with random timing. every try starts from a fresh copy of the card with the near miss (slot 1) and the traded save ... |
| [work/py/round.py](swap-read-save-file/work/py/round.py) | round.py WAY GAPSD JUMPSD SEED NAME : one whole round from power-on. normal saves -> setup -> tries with random timing (nothing aimed) -> Swap screen opened, saved ... |
| [work/py/round2.py](swap-read-save-file/work/py/round2.py) | round.py WAY GAPSD JUMPSD SEED NAME : one whole round from power-on. normal saves -> setup -> tries with random timing (nothing aimed) -> Swap screen opened, saved ... |
| [work/py/scan.py](swap-read-save-file/work/py/scan.py) | scan.py REF FILE.. : read copied save files. REF = the card before the tries (slot 2 new, slot 1 old). Read only. Says for every slot what the Reset left. |
| [work/py/setup.py](swap-read-save-file/work/py/setup.py) | setup.py START OUT SEED : from two normal saves (slot 1 old, slot 2 new) to a card with height 45 in every slot. Buttons only, uneven like a person. corner walk + save ... |
| [work/py/shop.py](swap-read-save-file/work/py/shop.py) | shop.py : from the Moleville inn room to the item shop, trade, and back. buttons only. searches a path once (with states), then plays it as plain buttons. |
| [work/py/sumr.py](swap-read-save-file/work/py/sumr.py) | sumr.py PREFIX : whole rounds: how many reached the end, tries per round |
| [work/py/try.py](swap-read-save-file/work/py/try.py) | try.py CARD OUT N GAPSD JUMPSD SEED : tries like a person, one after the other on the same card, real mid-frame Resets, nothing aimed. Each try: file select -> load slot ... |

No description inside, mostly helpers: `work/py/diffrun.py`, `work/py/fs.py`.

## smrpg-batch-speed
Notes: [NOTES.md](smrpg-batch-speed/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/odds2.py](smrpg-batch-speed/py/odds2.py) | odds2.py TABLE [LOGDIR] : exact odds from a table, no emulator. With LOGDIR (logs of try.py) it first replays every logged try by arithmetic and compares. |
| [py/ready.py](smrpg-batch-speed/py/ready.py) | ready.py : checks ready/SWAP_015_READY.srm from power-on: load slot 2, hold Up, B once, save over an old slot, one real mid-frame Reset, load, X menu, Swap |
| [py/repair.py](smrpg-batch-speed/py/repair.py) | odds per try, 015 alone: old save from the file (height 45) or remade by hand with the same timed press |
| [py/table.py](smrpg-batch-speed/py/table.py) | table.py CARD OUT [NEWSLOT] : the slow part, done ONCE per card. Loads slot NEWSLOT (0-3, default 1), holds Up, presses B on every frame from 236 to 312 after A, saves ... |

No description inside, mostly helpers (see the notes): `py/q12.py`.

## corner-routine-015-alone
Notes: [NOTES.md](corner-routine-015-alone/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [c8s.py](corner-routine-015-alone/c8s.py) | many fights (HP refilled): when does save byte C8 change? logs formation, press style, level up, mushroom etc |
| [cam1.py](corner-routine-015-alone/cam1.py) | random walk away from the block, come back by pushing into the corner, stand still, hop with Up held, save. which bytes 3C8-3E7 come out? |
| [camstill2.py](corner-routine-015-alone/camstill2.py) | real pictures: how many pixels does the room scroll between Mario first visible, landing, and the menu opening? |
| [camstill3.py](corner-routine-015-alone/camstill3.py) | corner re-save: does the picture scroll during the jump from the corner? good press (block starts down) vs bad press |
| [e2e.lua](corner-routine-015-alone/e2e.lua) | the written steps with buttons and Resets only, no save states, no memory writes after the card is in. eyes = block height at 40:2364 (69 low .. 187 high) |
| [lv1.py](corner-routine-015-alone/lv1.py) | N file: inn -> town -> map -> Booster Pass, list where things are |
| [lv2.py](corner-routine-015-alone/lv2.py) | Booster Pass: touch enemies, win with A, until Mario is LV 6. usage lv2.py seed |
| [lv3.py](corner-routine-015-alone/lv3.py) | FORCED shortcut (EXP edited to 196): one or more real fights, level up, back to town. which save bytes change? usage lv3.py seed nfights |
| [odds.py](corner-routine-015-alone/odds.py) | odds per try for every version with one model: gap between A and Reset ~ N(best,s ms), the game reads A 0-16.64 ms later; jump: tapping or one timed press |
| [rt.lua](corner-routine-015-alone/rt.lua) | one human-like try per call set. MODEL 'tap' or 'one'; SD = spread of the A-Reset gap in ms |
| [slop.py](corner-routine-015-alone/slop.py) | O or N file -> out of the inn and in, short Up, Left, Up, Left, Up, hop while the block is low, save -> power on, load, Up held, tap B -> save |
| [xjump.py](corner-routine-015-alone/xjump.py) | load the file with Up held, look at the X menu, close it, wait for the block's top, B as it comes down, save. same height/camera as the direct jump? |

No description inside, mostly helpers (see the notes): `runs.sh`.

## marios-pad-015-alone
Notes: [NOTES.md](marios-pad-015-alone/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [camlaw.py](marios-pad-015-alone/camlaw.py) | how does the resting camera follow Mario? residual = camera - position, by last walking direction |
| [camrooms.py](marios-pad-015-alone/camrooms.py) | how far does the camera move in each preset's save room (random walking, camera at rest)? |
| [inn2.py](marios-pad-015-alone/inn2.py) | simpler inn version: load, hold Left until he stops, small walk back, jump, save, load, jump, save. how often is the camera the same? |
| [iter1.py](marios-pad-015-alone/iter1.py) | FORCED camera bytes in a save: load, hold Up, jump at landing+w, save. what camera comes out? rooms 67 (006), 16 (000), 76 (002), 337 (inn N) |
| [pad.lua](marios-pad-015-alone/pad.lua) | the Mario's Pad steps with buttons and Resets only, from the two Moleville saves. positions are only read the way a person would look at the screen |
| [pad1.py](marios-pad-015-alone/pad1.py) | file (O/N) from the inn -> map -> Mario's Pad, buttons only; keep the state at the entrance |
| [pad2.py](marios-pad-015-alone/pad2.py) | Mario's Pad: walk from the entrance to somewhere around the block, jump with Up held, save (first save), then power on, load, timed jump, save (second save). usage ... |
| [pad5.py](marios-pad-015-alone/pad5.py) | Mario's Pad: walk from the entrance to somewhere around the block, jump with Up held, save (first save), then power on, load, timed jump, save (second save). usage ... |
| [padcam.py](marios-pad-015-alone/padcam.py) | every B frame around the good press: height and camera that end up in the save, at Mario's Pad. file alone on the card, slot 4 empty before |
| [padfix.py](marios-pad-015-alone/padfix.py) | worst first save (Mario touching the block, camera too high): load, hold Down n frames, Up+B, save. then the normal timed load+jump. does the camera come out at 48/164? |
| [padpos.py](marios-pad-015-alone/padpos.py) | state right after loading a Mario's Pad save (preset 000): from which spots does Up+B hit the block, and what camera comes out |
| [padq.lua](marios-pad-015-alone/padq.lua) | shorter Mario's Pad steps: NO extra camera save. slot 2 = new save, slots 3+4 = old save, slot 1 = target, refilled from slot 3 before every try |
| [padraw.py](marios-pad-015-alone/padraw.py) | no extra camera save: first save has camera y = c (164 to 182). load it, timed jump at frame n. height and camera in the new save |
| [padwin2.py](marios-pad-015-alone/padwin2.py) | which cuts pass for heights 49 (old) and 45 (new), same camera, at Mario's Pad |
| [rtp.lua](marios-pad-015-alone/rtp.lua) | one human-like try per call set. MODEL 'tap' or 'one'; SD = spread of the A-Reset gap in ms |

No description inside, mostly helpers (see the notes): `runp.sh`, `runq.sh`.

## swap-by-hand
Notes: [SWAP_BY_HAND_NOTES.md](swap-by-hand/SWAP_BY_HAND_NOTES.md)

| File | What it does, in its own words |
|---|---|
| [gb4.lua](swap-by-hand/gb4.lua) | walk back to the way out by eye: steer toward points, hop now and then; new random waits until no fight starts |
| [hit-rate/rt_a.lua](swap-by-hand/hit-rate/rt_a.lua) | one human-like try per call set. MODEL 'tap' or 'one'; SD = spread of the A-Reset gap in ms |
| [run.sh](swap-by-hand/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |

No description inside, mostly helpers (see the notes): `cj.lua`, `hit-rate/ra.lua`, `hu2f.lua`, `wall.lua`, `wide.lua`.

## more-setups-2026-12-25
Notes: [NOTES.md](more-setups-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [beat.lua](more-setups-2026-12-25/beat.lua) | same steps as the corner routine, but B goes on a music beat. land = frame Mario lands; the beat is 72 frames later (6th beat of the inn tune, 30 frames a beat, first ... |
| [e2e_beat.sh](more-setups-2026-12-25/e2e_beat.sh) | whole routine from power-on, buttons and Resets only, jumps on the beat (spread 1.5 frames), Resets aimed by script at 29.0-29.8 ms like the earlier check |
| [first_cut.py](more-setups-2026-12-25/first_cut.py) | FORCED: old save with only the party size byte 3C2 taken from the new one (cut 3C3), sum repaired by hand. Party? Swap? |
| [runbeat.sh](more-setups-2026-12-25/runbeat.sh) | A: 5 old saves made with B on the beat; B: 8 new jumps on each, stopped at the last Yes; C: random Resets on those, no aiming |
| [runreset.sh](more-setups-2026-12-25/runreset.sh) | C: random human-like Resets (gap spread 10 ms, no aiming by script) on the prepared jumps, 50 s per part |
| [sim.py](more-setups-2026-12-25/sim.py) | minutes to a hit by hand, calculated. times in s: BOOT reset->file picked 11.5, LOAD file picked->jump 4.1, MENU jump->A on Yes 3.5, SLACK 2 per boot, LOOK X menu 4 ... |

No description inside, mostly helpers (see the notes): `aud.py`, `bit.py`, `sim2.py`, `sv1.py`, `sv2.py`.

## earlier-start-012-2026-12-25
Notes: [NOTES.md](earlier-start-012-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [a4.lua](earlier-start-012-2026-12-25/a4.lua) | from power-on, buttons and one timed Reset, no save states, no writes after the card is in |
| [full.sh](earlier-start-012-2026-12-25/full.sh) | one whole run from the two plain presets, no save states loaded: full.sh RUN |
| [loop.lua](earlier-start-012-2026-12-25/loop.lua) | the written loop, continuing the same run: no save states, no memory writes. Judge slot 1 only by what file select shows |
| [mf2.lua](earlier-start-012-2026-12-25/mf2.lua) | 5 copies of the after-Bowser save made like a person would (load slot 3, one press, save over slot 1), 8 human-like jumps of file 2 on each |
| [mf3.lua](earlier-start-012-2026-12-25/mf3.lua) | fast human-like Resets on the 40 jumps: gap normal 37.7 ms (spread 10), pad phase random |
| [r2.py](earlier-start-012-2026-12-25/r2.py) | 012 and 016: same shop visit, then corner routine and save. which bytes still differ? |
| [runs.py](earlier-start-012-2026-12-25/runs.py) | longest stretch without a break for every pair of presets saved at one block (camera, height, facing, menu bytes taken as equal), N without the swap flag, O with it |
| [sc.lua](earlier-start-012-2026-12-25/sc.lua) | sum check: slot 1 = after-Bowser save whose coins/items make the wide window pass. bytes come from the 012 file up to cut 300 hex, rest from the traded file, coins +3 ... |
| [st.lua](earlier-start-012-2026-12-25/st.lua) | the written setup from the two plain presets (slot 1 = 016, slot 2 = 012), buttons only |
| [t6.py](earlier-start-012-2026-12-25/t6.py) | watch $7000-$7043 while Mario runs about: does touching a field enemy change $7006? |
| [trade012.py](earlier-start-012-2026-12-25/trade012.py) | Which Moleville shop trade makes ChessScholar's after-Bowser save fit preset 012 (JP 1.0)? python trade012.py --coins 823 --items "61 63 66 66 66 67 67 67 69 6B 6F 75 75 ... |

No description inside, mostly helpers (see the notes): `hopk.lua`, `s1.lua`, `s2.lua`.

## new-game-no-presets-2026-12-25
Notes: [NOTES.md](new-game-no-presets-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [ng.lua](new-game-no-presets-2026-12-25/ng.lua) | human-like play from ChessScholar's own New Game movie (frame 176,522): Mario's Pad save, Tower, Bowser, Pick Me Up trade, Mario's Pad save |

## no-jump-timing-2026-12-25
Notes: [NOTES.md](no-jump-timing-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [ez.lua](no-jump-timing-2026-12-25/ez.lua) | tries with no timed jump: Up held, B tapped at a human rate from the load on; the tapping goes on 10-60 frames after the hit |
| [j1.py](no-jump-timing-2026-12-25/j1.py) | Mario's Pad: hit the block at phase p, then leave the save menu by tapping B (Up held) and let the taps hit the block again. next height? |
| [j2.py](no-jump-timing-2026-12-25/j2.py) | Mario's Pad. for base files saved at height hs: first frame a B press is taken, and height for every press frame |
| [j3.py](no-jump-timing-2026-12-25/j3.py) | Mario's Pad: load, Up held, mash X until the menu is open, then mash B: height as a function of the frame the X menu opened |
| [j4.py](no-jump-timing-2026-12-25/j4.py) | Mario's Pad: sloppy first save (three ways of walking up), then load with Up held and B mashed at a human rate, save. what differs between second saves in 3C0-443? |
| [j6.py](no-jump-timing-2026-12-25/j6.py) | which held direction is needed after a load? mash B with '' or U or L..., compare 3C0-452 of the new saves made from O and N; and how long can the mashing go on after ... |
| [j7.py](no-jump-timing-2026-12-25/j7.py) | first save at Mario's Pad with everyday walking (no exact spots), Up held + B mashed at the block; then load, Up + mash, save. which walks always give camera 48,164? |
| [j8.py](no-jump-timing-2026-12-25/j8.py) | Melody Bay save block. first save after careless walking in the area around the block, Up+B once or mashed; then load, Up + B mashed, save |
| [j9.py](no-jump-timing-2026-12-25/j9.py) | Melody Bay: from which spots does Up+B reach the block, and where does Mario end up when a direction is simply held? + height by press frame after a load |
| [tp.py](no-jump-timing-2026-12-25/tp.py) | get from the Mario's Pad save (slot 2 = before Bowser, slot 3 = after) to the save block at Tadpole Pond, best-first search with states; pickles states |
| [tp4.py](no-jump-timing-2026-12-25/tp4.py) | walk to near the block at Melody Bay, save a state, list walkable spots around it, picture |
| [walk_ez.lua](no-jump-timing-2026-12-25/walk_ez.lua) | everyday walk: Up a bit, Left until clearly left of the block, a step down, Right until in front, Up + one B. no exact spots |

## moleville-012-015
Notes: [MOLEVILLE_RECIPE.md](moleville-012-015/MOLEVILLE_RECIPE.md)

| File | What it does, in its own words |
|---|---|
| [human.lua](moleville-012-015/human.lua) | plays the written steps with no save states; US=true for the vertical menu |
| [mole.lua](moleville-012-015/mole.lua) | Moleville 015 over 012, buttons only. MB='Left' (slot 2 to 1) on JP, 'Up' on US. MD = presses slot 1 to 4 |
