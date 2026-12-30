# Same camera at every save box with Up, Down, Left, Right only (JP 1.0, Dec 26 2026)
Goal: a better camera setup at all save boxes, using walls and corners. Camera and position are in the save (3D0-3E7) and count in the total.

## Routine
Start (all boxes): jump into the box, leave the save menu with B. Mario falls to exactly (box x, box y + 13). Same spot as after loading a file saved there.
Hold each direction until Mario stops. Walk, no Y (running changes the stop spot by 1 pixel in some rooms and breaks Tadpole Pond and Belome).
Last step: keep holding the direction, press B from 4 frames before to 10 frames after the box starts to come down (phase.py). Same 15 frames in all 8 rooms. Lowest hit (3D4 = 45) is +4.

| Room | Box | Holds | Jump | Camera saved x, y | Any jump moment? |
|---|---|---|---|---|---|
| 1E5 | Mushroom Kingdom inn | R U D U | U+B | 59.94, 538 | no, 33 of 64 |
| 03E | Kero Sewers entrance | R U L | U+B | 92, 521 | no, 15-16 of 64 |
| 13D | Land's End | D L D U R | R+B | 35.94, 27 | no, 15-16 of 64 |
| 010 | Mario's Pad | U L D U (also R D L U then L+B: 48, 166) | R+B | 48, 165 | yes, about 61 of 64 |
| 12D | Kero Sewers before Belome | R L U D | L+B | 171, 540.94 | no, 15-16 of 64; ghosts |
| 04A | Tadpole Pond | D R U R D (also L U R D) | R+B | 480, 119.94 | yes |
| 0E3 | Forest Maze | R U (out to 0E6), D (back), D L | L+B | 235, 85.94 | no, 17 of 64 |
| 151 | Moleville inn | D (out to 102), U (back), tap U 8-20 frames, L U R | R+B | -91, -5 | yes |

## Tests
- Snes9x, v.py: random start camera, uneven hold lengths, gaps or 1-3 frame overlaps between directions, random press moment, a real save each time. 140 of 140 walks ended on the same spot in 7 rooms. 12D from a loaded file: 32 of 36, a ghost got in the way in 4; after leaving the menu there instead of loading, 25 of 28 were lost to ghosts.
- With the press in the 15 frames, saved position, facing and camera were the same every time.
- Whole saves from the lowest hits: only 3D4 differs in 5 rooms. In 0E3 and 151 byte 497 also differs by 1-2, in 12D 3FC, 3FD, 418, 419, 496. Only matters for cuts behind those bytes.
- Load such a file, hold Up, mash B, save, twice in a row: camera unchanged (again.py). Mario's Pad goes from 165/166 to 164 on the first reload and stays. 03E can lose 1 pixel with a late hit.
- 12D with the ghosts beaten first: 20 of 20 (TEST ONLY: party stats were edited to win the 3 fights fast; loading a file there brings the ghosts back).
- BizHawk SubBSNES, from the 58:12.6 movie's own states: same stop spots and camera numbers as Snes9x in 1E5, 03E, 13D, 010, 04A, 0E3, 151 (boxcam.lua). 12D not confirmed there, a ghost touched Mario.
- No console test. No disproof by a separate check yet.

## Ruled out
- "Jump into the box, cancel, jump again" as one routine for all boxes: the camera does not follow when the box pulls Mario to its middle, so the first position stays in it. DEAD (tested in 6 rooms).
- Coming from the side with a gap before the box (1E5 R U D U L then R+B): only works if B comes 3 frames after Right. Not used.

## The other 34 boxes (all have a setup now)
Full list with camera numbers: guide/all_42_save_boxes.md (made by py/mklist.py). Routes were picked with the search (s2.py), then tested again with new random timing and the press inside the window; the counts in the list are from those later tests, 12 to 48 tries each, Snes9x only. For 043, 04C and 099 all runs of the chosen route are added up.
- Several rooms needed more than one try at a route: 099 had 8 other routes that were tested and mostly missed the box more often, 043 two.
- Different press moment, chosen after looking at every press moment, then checked with new runs: 0C9 -18 to -6 frames, 1D8 -10 to 0, 0B0 +2 to +14 (0 = first frame the box comes down). With the normal window 1D8 varies by 2 pixels and 0B0 by 1.
- 0C9: only works from the back door (027, Down back in, Down, Down+B). 0B0: hold Left about 32 to 64 frames after coming back in, so Mario is at x 624 to 654, then Up slides him into the crate corner (623, 96).
- 04C: 29 of 46, enemies in the way. 099: 31 of 34, 3 misses, reason not looked at.
- 11 rooms had no preset save there, so the start file was an edited preset (room and position). Story state may change people and objects in a room.

## In short (as written for the log)
- REAL in emulators, HUMAN by random-timing test, JP 1.0, no console and no disproof yet: same camera and spot at all 42 save boxes with Up/Down/Left/Right only. Start = jump into the box, leave with B. Inputs: smrpg-savebox-cam/guide/all_42_save_boxes.md.
- DEAD: "jump in, cancel, jump again" as one routine for every box (camera keeps the first position, 6 rooms tested).

## Files
guide/ (pictures), py/s2.py (search), g.py (map of stop spots), v.py (human-like test), fine.py, phase.py (press moment), again.py (reload), same.py (byte compare), sheet.py + guide_pics.py (pictures), mklist.py (full list), c9*.py, b0*.py, ph1.py, nb3.py (single rooms), out/rest*.txt and win_*.txt (other 34 boxes)
