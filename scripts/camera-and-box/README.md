# Camera and box height: scripts

What came out: [docs/camera-and-box/README.md](../../docs/camera-and-box/README.md) and the full log [findings/by-hand.md](../../findings/by-hand.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [smrpg-savebox-cam](smrpg-savebox-cam/) | Finds steps that give the same camera at all 42 save boxes |
| [smrpg-disproof-camera](smrpg-disproof-camera/) | Separate check of that list |
| [smrpg-hunt-swapbox](smrpg-hunt-swapbox/) | Search for a way to hit the box at the same height every time |

## smrpg-savebox-cam
Notes: [NOTES.md](smrpg-savebox-cam/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/again.py](smrpg-savebox-cam/py/again.py) | again.py : take real saves made by v.py, load them, hold Up and tap B by hand until the menu opens, save, twice in a row. does the camera stay? |
| [py/fine.py](smrpg-savebox-cam/py/fine.py) | fine.py ROOM ROUTE DIR [door] : every press moment of the 64-frame cycle, two cycles; camera by box height |
| [py/g.py](smrpg-savebox-cam/py/g.py) | g.py ROOM [B=sec] [T] : 1) 8 workers map where Mario stops (position graph: hold a direction until he stops, with the path), 2) search on that map with the camera ... |
| [py/guide_pics.py](smrpg-savebox-cam/py/guide_pics.py) | guide_pics.py : one picture per step (Mario at rest after each hold) for one route |
| [py/nb3.py](smrpg-savebox-cam/py/nb3.py) | 12D without ghosts (test only: stats edited so that the fights are won at once). are beaten ghosts gone, and does the routine work then? |
| [py/phase.py](smrpg-savebox-cam/py/phase.py) | when must B be pressed? finds the box's own height in memory, then lists for each press moment (frames after the box starts to come down) the camera |
| [py/same.py](smrpg-savebox-cam/py/same.py) | whole-save comparison: which bytes differ between saves whose camera is the low-box camera |

No description inside, mostly helpers (see the notes): `py/boxcam.lua`, `py/mklist.py`, `py/ph1.py`.

## smrpg-disproof-camera
Notes: [RESULT.md](smrpg-disproof-camera/RESULT.md)

| File | What it does, in its own words |
|---|---|
| [py/batch.py](smrpg-disproof-camera/py/batch.py) | batch.py name start slot steps jump seed secs [flags] : one worker, repeats the written steps and logs each save as one JSON per trial |
| [py/cam.py](smrpg-disproof-camera/py/cam.py) | Fresh player for the camera disproof. Reads memory only to act like eyes; never writes game or save memory. |
| [py/mon.py](smrpg-disproof-camera/py/mon.py) | Monstro Town: leave the small room (10B) with only Down+Left held, fall into the hole, save. Then load that file, hold Up, save again. |
| [py/mon3.py](smrpg-disproof-camera/py/mon3.py) | Monstro Town: leave the small room (10B) with only Down+Left held, fall into the hole, save. Then load that file, hold Up, save again. |
| [py/sweep.py](smrpg-disproof-camera/py/sweep.py) | sweep.py name start slot steps jump : one clean walk, then the jump at every frame -14..24 around the first frame of coming down |

No description inside, mostly helpers (see the notes): `py/mon2.py`, `py/summ.py`.

## smrpg-hunt-swapbox
Notes: [NOTES.md](smrpg-hunt-swapbox/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/buf.py](smrpg-hunt-swapbox/py/buf.py) | buf.py ROOM OUTDIR BACKDIR SRM : is a B press during the door fade stored? hold BACKDIR through the door, press B k frames after the walk to the door starts |
| [py/floor.py](smrpg-hunt-swapbox/py/floor.py) | floor.py : floor height around every save box (TEST ONLY, Mario's position is poked). Looks for a lower or higher floor under a box |
| [py/floor2.py](smrpg-hunt-swapbox/py/floor2.py) | floor2.py : like floor.py but Mario is put in mid jump first, so he really falls (TEST ONLY, position poked). Shows what he can stand on around each box, objects too |
| [py/load.py](smrpg-hunt-swapbox/py/load.py) | load.py ROOM SRM KEYS : frame by frame after picking the file: does a held direction steer Mario while he drops in? |
| [py/tab.py](smrpg-hunt-swapbox/py/tab.py) | tab.py ROOM SRM DIR K0 K1 : load the file, hold DIR from the start, press B (3 frames) at frame k. Prints jump frame, saved height |
