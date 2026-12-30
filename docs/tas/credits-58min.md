# Super Mario RPG (JP 1.0): credits in 58 minutes, no saved games in any slot

From power-on to the D of THE END at 58:12.6, with a normal New Game. **There must be no saved games in any slot.** The save memory itself can be blank, erased, all zero or random. With a real saved game in even one slot the movie fails. Only buttons and 12 Resets. TOOL-ONLY. The older version took 61:02.7.

## Play it
Use a separate BizHawk 2.11.1 copy with its own save folder (core SubBSNESv115+). Do not play the .bk2 in your normal BizHawk without a backup: BizHawk writes the movie's save memory into its save folder.

## What happens
| Time | Movie frame | Step |
|---|---|---|
| 0:01 | 45 | Reset, so that the save check at power-on takes the same time with every tested save memory that holds no saved games |
| 1:54 | 6,820 | Reset inside the Thunderbolt of the title demo. It fills the leftover memory that fights read |
| 1:54 | 6,821 | New Game. ChessScholar's own movie, up to frame 60,090 |
| 16:55 | 61,000 | Back to the Mushroom Kingdom inn: normal save in slot 1 |
| 18:34 | 66,954 | Mushroom Kingdom shop: buys Pants, sells Honey Syrup, Kerokero Cola and Wallet, so that the save total fits the next Reset |
| 19:09 | 69,026 | Kero Sewers save over the inn file, Reset between the two halves of the room number (Reset Instruction number 10085): Land's End |
| 19:30 | 70,333 | One normal save in Land's End, then a plain Reset |
| 20:04 | 72,346 | Same shop: buys 2 Honey Syrups and Jump Shoes, sells 1 Honey Syrup, Pants and those Jump Shoes. Save total for the later warps |
| 22:51 | 82,375 | Belome beaten |
| 25:48 | 93,061 | Tadpole Pond save over an older file, Reset in the middle (9109) |
| 26:07 | 94,176 | Inn save over that, Reset in the middle (8906) |
| 26:20 | 94,932 | FIRST WARP: Forest Maze, without Rose Town |
| 31:59 | 115,300 | Bowyer beaten, Geno in the party |
| 33:40 | 121,407 | Mario stands still for 4 frames. The Bowyer fight reads leftover cartridge memory and can end up to 2 frames late. This wait absorbs it |
| 33:48 | 121,925 | Forest Maze save over the Land's End file, Reset in the middle (10097) |
| 34:07 | 123,036 | Inn save over that, Reset in the middle (8916) |
| 34:25 | 124,138 | Mario's Pad save over that, Reset in the middle (8915) |
| 34:39 | 124,964 | SECOND WARP: Moleville Mines with Mallow and Geno |
| 35:32 | 128,132 | Moleville shop: buys Punch Glove, Finger Shot, Cymbals and 3 Work Pants |
| 38:02 | 137,182 | Croco beaten the second time |
| 40:47 | 147,097 | Punchinello beaten |
| 45:19 | 163,454 | Mine cart ride done |
| 46:45 | 168,613 | Moleville inn: normal save in slot 1, then one night for 10 coins, so that the save total is 10 lower |
| 47:06 | 169,854 | Normal save in slot 2, plain Reset |
| 47:24 | 170,962 | Mario's Pad file saved over slot 1, Reset in the middle (10090) |
| 47:43 | 172,072 | Slot 2 file saved over slot 1, Reset in the middle (8915): Geno is out of the party |
| 49:20 | 177,943 | Bowser joins third at Booster Tower. Swap is on |
| 49:32 | 178,646 | Swap 224 with 226: "a room change is waiting" |
| 49:33 | 178,732 | Hidden test room |
| 49:39 | 179,045 | "Ending (from afterwards)" picked. Last button |
| 58:12.6 | 209,900 | the D |

## Checks
- Played from power-on without any script pressing buttons, 4 of 4: save memory all blank (FF), all zero, and two different random fills. All 166 room changes on the same frames and the same game memory at frame 210,500, after THE END. File: SMRPG_JP_Credits_no_saved_games_58min.bk2, SHA-1 EFAD2BBC15ADE82A3AC98A11170DA42D99F0431B.
- The first version of this route (r3a.bk2) failed with blank save memory: the Bowyer fight read a leftover byte, ended 2 frames late, and the next Reset missed. The 4 frames of waiting after Bowyer fix that.
- The D was found by looking at each picture: 209,899 has THE EN, 209,900 has THE END.
- Independent check with only this page and the movie, clean BizHawk: held 4 of 4 without a saved game (blank, new random, four erased saves, other console memory at power-on). Failed 6 of 6 with real saved games: all four slots, slots 2 to 4 together, and one save in slot 1, 2, 3 or 4.
ROM: SHA-1 A9CD97041C4F8ACF135D1FFB0A172748B5B976DE. The movie holds no save state and no save memory. The rerecord count is 0 because the file was built by script.

## Limits
- Needs all four slots free of saved games. Erased saves are fine.
- Needs BizHawk's fast core settings as they are by default. With FastPPU, FastDSP and FastCoprocessors off it falls out of step in the first scene. That is a warning sign for a real console.
- Tested on an accurate emulator core (SubBSNESv115+), not on a console.
- Eight Resets need their exact Reset Instruction number. Six of them have only that one number that saves exactly the same bytes, two of them (10097 and 10090) also have the next higher one.
- US version not tested.
- Still slow in places: the part up to frame 60,090, the mine cart ride and the walks were not optimised.
