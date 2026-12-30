# Same camera and same box height at the save boxes (JP 1.0)

State of Dec 27 2026.


## Why it matters
A save stores the box's height when Mario hits it (byte 3D4) and the camera (bytes 3D8-3E7). For Swap the Reset lands after these bytes, so both files must have the same ones.
| Both files have | Stopping points for Swap | Odds |
|---|---|---|
| same camera and same height | 125, 0.32 ms | 1 in 99 measured |
| same camera, other height | 14, 0.04 ms | 1 in 690 measured |
| other camera | only cuts before 3D8 work | |
**It does not matter** when the Reset lands before 3C0: Kero Sewers, early setup, Mario's Pad mix. For the Super Suit dupe the camera widens the window (2.08 to 2.52 ms), the height isn't in play because there is no jump.

## Camera: solved in the emulator
- Full list for all 42 boxes, with camera numbers: [`all-42-save-boxes.md`](all-42-save-boxes.md). Only Up, Down, Left, Right into walls, then B.
- REAL in Snes9x with human-like timing. Second check from the written steps: 457 of 462 at the 8 boxes of the TAS route. 27 of 42 boxes rechecked, 15 not. **No console test, not rechecked in BizHawk.**
- Boxes used for Swap:
| Box | Hold until Mario stops | Jump with | Same camera |
|---|---|---|---|
| Moleville inn (151) | Down (out the door), Up (back in), short tap Up (at most 21 frames), Left, Up, Right | Right + B | 12 of 13 |
| Mario's Pad (010) | Up, Left, Down, Up | Right + B | 16 of 16 |
| Rose Town inn (05F, 060) | Down, Left, Up | Up + B | 14 of 14 |
| Mushroom Kingdom inn (031) | Right, Up, Left | Up + B | 14 of 14 |
- Without any walk: load and jump at once keeps the camera the file already had. At Mario's Pad, after a load, hold Up and mash B: camera equal in 36 of 36 saves.
- Moleville inn, older corner routine with Up + B: `../by-hand/steps-015-alone.md`. Use ONE method for both files, never a mix.
- Monstro Town hole: hold Down + Left from inside the small room, through the door, until the save menu opens (19 of 19). Make both files the same way: straight from the door, or load and hold Up.

## Box height: OPEN, the main lead for Swap
See `box-height.md` for all numbers and what is ruled out.

## Files
- `box-height.md`: how the height moves, how often two jumps match, what was tried
- `all-42-save-boxes.md`: camera steps for every box
- Pictures of 8 boxes: `images/save-boxes/`
- Working folders: `smrpg-savebox-cam`, `smrpg-disproof-camera`

