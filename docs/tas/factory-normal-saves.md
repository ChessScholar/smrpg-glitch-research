# Smithy's Factory using only slots the game has saved to (JP 1.0 TAS, Dec 25 2026)

Smithy's Factory 52 minutes after power-on with Mario LV 4, Mallow LV 5, Geno LV 7. The trick does not use a never-used slot. Buttons and two Resets, no memory edits, no save states in the movie.

## Play it
Use a separate BizHawk copy with its own save folder. Do not play the .bk2 in your normal BizHawk without backing up your save first: BizHawk writes the movie's save memory over `Super Mario RPG (Japan).SaveRAM`.
- `movies/SMRPG_JP_Factory_normal_saves.bk2`: 191,811 frames (53:11), core SubBSNESv115+.

## Steps
| Time | Frame | Step |
|---|---|---|
| 0:00 | 1 | ChessScholar's own movie "Up to KGGG.bk2", frames 1 to 176,521, unchanged. Ends outside Dyna and Mite's house in Moleville, after the mine cart. |
| 49:06 | 177,037 | Moleville inn block. Save 1, slot 1 (normal, finished). Party of three. |
| 49:29 | 178,444 | Through Booster Pass to Booster Tower. Bowser joins at 182,245, which sets the Swap flag 7062.2. Say no to the lesson. |
| 50:49 | 183,287 | Same block. Save 2, slot 2 (normal, finished). Party of four. |
| 50:50 | 183,292 | Plain Reset. Load slot 1. |
| 51:11 | 184,546 | Wait 20 frames, hop, save over slot 2, はい (Yes). |
| 51:11 | 184,547 | Reset at instruction 10186. 10178 to 10194 all work (17 in a row, cuts 433 to 443). |
| 51:26 | 185,480 | Slot 2 loaded: party of three from save 1, Swap flag from save 2. |
| 51:29 | 185,664 | Swap screen: Right, Down x171, Left, A, Right, Down x51, A, Down x5, Left, A, Right, Up x52, A, B. |
| 51:46 | 186,682 | Map: Right, A, Right, A. Rose Town (sets 7070.7). Walk out. |
| 51:54 | 187,159 | Map: Right, Up, Right x3, A, Up, Left, Up, A, Up, A. Bowser's Keep, in and out (sets 7070.5). |
| 52:09 | 188,015 | Map: Up, A. Smithy's Factory, room 350. Scene, then on foot into room 220 at 53:03. |

## Why the two saves fit
Bytes 0 to 432 of the two saves differ only in party size, the fourth member, byte 40A and the jump byte 3D4. With the same 3D4 (BA in both), cuts 433 to 443 leave the sum unchanged. No shop trade is needed.

## Starting contents of the save chip
- The trick (FORCED test, slots refilled by script just before save 1, then the movie's own buttons to the end): 00 and two random fills, 3 of 3 end in room 220, same frame and spot as the FF run. Byte 0 of each slot was set to FF in this test, because the game does that itself at power-on (seen by frame 30 with 00 and random fills).
- Same test without setting byte 0: 0 of 3. The save menu then does the marking itself when it opens, save 1 never gets written, and the movie loads nothing. Most likely the check delays the menu and the A press comes too early (the missing save is seen, the reason is a guess). A real power-on does not leave the slots like this.
- The whole movie from power-on: works with FF only. 00 and two random fills go off track at the Hammer Bros fight (first difference near frame 24,170) and Mario loses.
- Why: at power-on the game checks each slot and skips one that already starts with FF, so the check takes a different time. One extra Reset at frame 41 evens that out and gets every fill past Hammer Bros, but they still split later (00 at 43,497, one random at 40,086, the other between 102,050 and 106,000). There the game runs one frame late on a busy frame. Copying the leftover bytes over at that point does not cause it, so it is timing the emulator carries and not a value the game reads. How the leftovers shift that timing was not found.
- So the button list of the ordinary play is tuned to an FF start. The route is not. A cartridge with other contents needs the same route with re-timed fights, or its save chip set to FF first.

## Limits
- TOOL-ONLY as built (Reset window 17 instructions; roughly 40 microseconds, estimated and not measured).
- Not tested: US, console, fights in the Factory, finishing the game, separate check. Not optimised.

## Short version
- REAL, TOOL-ONLY (JP 1.0, BizHawk SubBSNES core, as a movie from power-on, 3 of 3 with identical logs; separate check still to do; US not tested): Smithy's Factory at 52 minutes with Mario 4, Mallow 5, Geno 7, using only slots filled by normal saves. ChessScholar's movie to Moleville, inn save, Bowser joins at the Tower, second inn save, Reset, first game saved over the second with a Reset at instruction 10186 (10178 to 10194 work), then the known two swaps (279 presses). No shop trade: only byte 3D4 has to match.
  Slot contents don't matter to the trick (FORCED refill with 00 and two random fills, byte 0 marked FF like the game does at power-on: 3 of 3; without that mark 0 of 3, the movie's first save is missed). The movie file itself needs an FF start, because other contents shift the timing of the ordinary play.
- NOTE (JP 1.0, BizHawk): the save chip's starting contents change later play even in a new game. FF, 00 and random starts split at the Hammer Bros fight, because the power-on slot check skips slots that start with FF. A TAS or RNG manip from power-on should state its starting save contents.

## Checks
- The movie was played from power-on 3 of 3 with no script pressing buttons (save chip all FF at the start). The three logs are identical: room 350 at frame 188,522 (52:17), room 220 at 191,306 (53:03), end in room 220 with 604 coins.
- The movie holds inputs only: no save state, no save memory, two Resets. Save states were used while building it. The video's picture was recorded from a state at frame 176,521 and shows the same inputs.
- `nv2_extra_first_reset.bk2` (not in this repository) is a failed try at making the file work with any starting contents. Don't use it.
