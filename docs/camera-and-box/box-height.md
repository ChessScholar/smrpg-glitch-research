# Box height (save byte 3D4) (JP 1.0)

Answers: how the height moves, how often two jumps give the same one, what was tried to fix it.

## How it moves
- The box bobs in a loop of 64 frames. Values 45 (lowest) to BB (highest), hex.
- It stays at the lowest value for **3 frames in a row**, longer than anywhere else. Around it, one value per frame: 49 47 46 **45 45 45** 46 47 49.
- All 42 save boxes use the same script (event 80, movement 120).
- Pressing B 4, 5 or 6 frames after the box starts to come down gives the same height at most boxes (3, 4 or 5 in Forest Maze and Booster Tower). In the normal jump stretch (3 frames before to 10 after) there are 9 different values.
- Each step in height changes the save total, so a pair that needs an exact height difference (009 over 015: 122 and 140 decimal) needs both jumps right.

## How often two jumps match
| Way | Same height | Source |
|---|---|---|
| Two jumps at random moments | about 1 in 30 | measured/calculated |
| Moleville inn, jumping on the music beat, 25 ms spread | 45% of tries | BizHawk, 7,495 tries |
| Mario's Pad, load, hold Up, mash B | 92 of 324 pairs (28%) | BizHawk |
| Moleville inn, tapping B while the file loads | about 1 in 3 | by-hand tests |
| Mushroom Kingdom inn, hold Up, mash B | height 51 in 37 of 60 | dupe tests |
| Melody Bay, first presses after a load | 45 46 47 49 4B 4E 51, about 1 in 6 or 7 | DEAD as an improvement |

## Music cue for the lowest height (Moleville inn, after a load only)
First note = 1, press B on 6, 2.5 s later (frames 306 to 308 after picking the file). IDEA, HUMAN by calculation, worked in 1 of 1 whole run with aimed Resets. Details: `../by-hand/timing-and-practice.md`.

## Ruled out as a way to get the same height every time
| Idea | Result |
|---|---|
| Holding B through the load | DEAD, tested. The press must be new |
| Held buttons, short hops, X menu first, save menu first | DEAD, tested at the Moleville inn |
| X menu first, then mash B at Mario's Pad | the box is then on the steep part of its loop (59 to 8C), worse |
| Leaving the save menu and hitting the box again | no fixed height |
| B early in a door fade; held directions while loading; a higher or lower floor under the box | tried without success, details not written up |

## Being tested or open
- Stored presses in the air and after the X menu (started, not finished). Known: B pressed while the X menu fades out is stored and Mario jumps on the first free frame.
- Presses before frame 224 after picking the file are ignored at Mario's Pad, so the first press that counts falls in the first 6 to 9 frames.
- A way around it: two Resets (the height doesn't matter, but the save file must be read in between), `../save-cut/worked-once.md`.


