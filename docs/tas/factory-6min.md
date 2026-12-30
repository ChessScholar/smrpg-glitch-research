# Smithy's Factory from the first save block (JP 1.0 TAS)

Level 1 Mario, alone, 0 coins, in Smithy's Factory about 6 minutes after power-on. New game, empty save memory, buttons and one Reset. No memory edits.

## Play it
Use a separate BizHawk copy with its own save folder.
Do not play the .bk2 in your normal BizHawk without backing up your save first: BizHawk writes the movie's save memory to `Super Mario RPG (Japan).SaveRAM` in its save folder.

- `movies/SMRPG_JP_Factory_first_save.bk2`: the movie, 22,547 frames, core SubBSNESv115+ (needed for a Reset inside a frame).

## What happens
| Time | Frame | Step |
|---|---|---|
| 0:00 | 1 | Power-on, new game. The first 17,060 frames are inputs copied from ChessScholar's own movie "Up to KGGG.bk2". |
| 4:46 | 17,169 | Under the save block at Mario's Pad (room 16, about 160,288). Wait 1 frame, hop on. |
| 4:49 | 17,365 | A on slot 1. |
| 4:49 | 17,366 | Reset at instruction 9232 of the next frame. The save is cut at byte 455. |
| 5:00 | about 18,000 | File select shows LV 1 and a star, no place name. Load it. |
| 5:11 | 18,665 | Leave Mario's Pad. Map: Up, A (To Bowser's Keep), A. |
| 5:16 | 19,008 | Exor scene plays, then Vista Hill, then the map. |
| 5:49 | about 20,970 | Map: Up, Up (To the Weapon World), A. |
| 6:01 | 21,719 | Room 350, then on foot into room 220 (6:04). Smithy's Factory. |

## Why it works
The game writes a save from front to back. The Reset stops it at byte 455, so everything after that is still FF from the never-used slot. FF means "flag on", so nearly all later story flags are on, including the ones that open the Factory on the map. The game loads the file because its sum happens to fit (it depends on byte 3D4, which follows the save block's bob: 6E fits, 68 is 6 too low).

## Limits
- One instruction wide: 9232 works, the 16 others tried from 9224 to 9240 do not. TOOL-ONLY.
- The slot must be FF, never used. True in BizHawk and on the flash cart presets; unknown on an original cartridge.
- No Swap command in this file (it needs a cut at 452 or earlier), and none is needed.
- The star flag at save byte 466 is on, so save blocks probably refuse to save (seen on an earlier file of this kind, not tried here).
- Not tested: fights in the Factory, finishing the game, US version, console.
- Control: the same route after a normal, finished save. The map stays closed after the Exor scene (Up does nothing).

## Checks
- Final movie played from power-on 3 of 3 with no script pressing buttons, one of them with the emulator set to its usual SNES core. The three logs are identical and all end in room 220.
- ROM: SHA-1 A9CD97041C4F8ACF135D1FFB0A172748B5B976DE, listed as a good dump "Super Mario RPG (Japan)" in BizHawk's database, version byte 0, its own checksum 4575 matches.
- The movie holds inputs only: no save state, no save memory, one Reset. Save states were used while searching for the timing, never in the movie. The rerecord count in the file says 0 because it was built by script; ignore it.

## Short version
- REAL, TOOL-ONLY (JP 1.0, BizHawk SubBSNES core, 3 of 3 from power-on as a movie, separate check still to do; US not tested): Smithy's Factory at 6:04 with level 1 Mario alone from the FIRST save of a new game. Mario's Pad block, slot 1 never used (FF), nothing bought, Reset at instruction 9232 of the frame after A (cut 455, 3D4 = 6E). Then map Up, A, A, Exor scene, Up, Up, A = room 350, Up-Right = room 220.
  No Swap in this file (cut above 452) and none needed; the Exor scene is needed because it sets 7053.1. Control with a finished save: Up does nothing after the scene. Not tested: fights, finishing the game, console.

## Does it hold on an original cartridge? (added Dec 25, later)
UNKNOWN. The movie needs slot 1 to start as all FF (BizHawk's fill). No dump or measurement of a never-used SMRPG slot was found (web search, TASVideos, chip maker notes).
- FORCED test (JP 1.0, BizHawk, movie state just before the save, slot 1 refilled by script, all 161 Resets from instruction 9080 to 9240): FF loads at 9232 only. 00, 55, 60, AA and three random fills: 0 Resets give a file that loads.
- Marks needed past the cut: 458 bits 3 and 5 (Vista Hill, Keep and Factory shown), 460 bits 7 and 5 (roads). Nothing past the cut has to stay off. The sum over 0-7FB must also fit the leftover check number at 7FC.
- One-value fills (calculated from this save, script fills.py): only values with bits 3, 5 and 7 on can work at all. Of those B8 B9 BA BB BC BD BF E8 EA EE F8 F9 FC FF have a cut whose sum is within reach of the jump timing. 00, 55, 60 and AA can't.
- TASVideos rules (read Dec 25): a custom starting RAM state is allowed only if proven possible on console. 5594S (Wizardry V) uses the emulator's own fill and was accepted. 5883S (Super Mario World) starts from prepared save memory, was an April 1 entry, and was rejected ("in violation of the various rules", reason Joke). 7211S (Illusion of Gaia) fills all slots by normal play first.

## Short version of the above
- UNKNOWN, needs hardware: what a never-used SMRPG slot holds on an original cartridge. Not found on the web. The 6-minute Factory TAS (JP 1.0) needs FF; with 00, 55, 60, AA and three random fills (FORCED, BizHawk) none of 161 Resets gave a file that loads.
- DEAD (all 55 JP presets): opening the Factory straight from a Reset mix of two normal saves before the Keep. A mix only holds bytes from its two saves, and save byte 460 is 08 in every preset up to 018; bit 7 first shows up in preset 043, bit 5 in 046.

A second movie that only uses slots filled by normal saves is described in `factory-normal-saves.md`.
