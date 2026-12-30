# TAS movies: which file is which (JP 1.0, BizHawk 2.11.1, SubBSNESv115+)

Answers: which file, what it needs, where the Resets are. Frames counted from 0 as in TAStudio. Files are in `movies/` unless marked otherwise.

| File | What | Resets (frame / Reset Instruction) | Plays |
|---|---|---|---|
| not in the repository | credits 13:43.54 (D at frame 49,494), with an opening by 0xwas | 16194 / 9246, 19173 / 9059 | 3/3 |
| `SMRPG_JP_Credits_TAS_1343.bk2` | credits 13:43.6 (D at 49,497), last press 7:19.4. Parts of the opening by **0xwas**: file select, name entry, Bowser fight and the way through Mario's house | 16197 / 9232, 19176 / 9059 | 3/3 |
| not in the repository | credits 13:51.9, parts by 0xwas | | 3/3 |
| `SMRPG_JP_Credits_TAS_baseline.bk2` | credits 17:13 (D at 62,080), last press 8:40 | 17365 / 9232 | 4/4 |
| `SMRPG_JP_Credits_no_saved_games_58min.bk2` | credits 58:12.6 (D at 209,900), 12 Resets | see the guide | 3/3 + 4/4 disproof |
| `SMRPG_JP_Credits_any_cartridge.bk2` (older version of the 58-minute movie, not in the repository) | credits 61:02.7 (D at 220,123), 4 Resets | 44, 6819, 190116, 191371 / 10186 | 4 kinds of save memory, not real saves |
| `SMRPG_JP_Factory_first_save.bk2` | Factory 6:04 | / 9232 | 3/3 |
| `SMRPG_JP_Factory_normal_saves.bk2` | Factory 52 min; the first 49 minutes are ChessScholar's own play | / 10186 (10178 to 10194) | 3/3 from FF |

- The 13:43.6 movie needs slots 1 and 2 never used (all FF), BizHawk 2.11.1 and the core SubBSNESv115+. A new BizHawk save folder is all FF.
- The 58-minute movie needs all four slots free of loadable saved games.
- Guide to the 58:12.6 movie with every step and time: `credits-58min.md`.
- Some notes count frames from 1 (README of 13:43.6, the log for the 61-minute movie), TAStudio from 0.
- Use a separate BizHawk copy: playing a .bk2 overwrites the save file in that copy.
- `scripts/lua/find_reset.lua` finds the range of working Reset Instruction numbers by itself.

## How the routes work
- 13:43: cut first save at Mario's Pad (cut 455), second cut in Monstro Town (452) turns Swap on with Mario alone, swap 224 with 226 = debug room 000, swap 185 with 226 = ending room 1E6.
- 58:12.6: two cut saves warp to the Forest Maze and Mines with Geno, two more take Geno out, Bowser joins 3rd, swap 224 with 226, the debug room menu has the ending.
- Fights read leftover cartridge memory: wait for the title demo's Thunderbolt and press Reset inside it (frames 6,815 to about 7,120) and later fights play the same on blank, zero and random memory.
- One firework must be bought, or the credits freeze with a blank-slot count of 255.

Working folders: `smrpg-credits-tas`, `smrpg-factory-tas`, `smrpg-anycart-tas`, `smrpg-disproof-58min`.
