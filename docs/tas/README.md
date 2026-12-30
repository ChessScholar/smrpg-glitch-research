# TAS movies (JP 1.0, BizHawk 2.11.1, core SubBSNESv115+)

State of Dec 27 2026. All TOOL-ONLY, emulator only, no console.

| Movie | Time | Needs | Disproof | In this repository |
|---|---|---|---|---|
| New game to the D of "The End" | **13:43** | two never-used slots (all FF) | none | `movies/SMRPG_JP_Credits_TAS_1343.bk2` (13:43.6, parts of the opening by 0xwas) |
| The same, first own version | 17:13 | two never-used slots (all FF) | none | `movies/SMRPG_JP_Credits_TAS_baseline.bk2` |
| The same without blank slots | **58:12.6** | no loadable saved game in any slot | held 4/4 with that limit | `movies/SMRPG_JP_Credits_no_saved_games_58min.bk2` |
| Smithy's Factory | **6:04** | slot 1 never used (all FF) | none | `movies/SMRPG_JP_Factory_first_save.bk2` |
| Factory from normal saves | 52 min | FF start | none | `movies/SMRPG_JP_Factory_normal_saves.bk2` |

Details per movie: `movies.md`, `credits-58min.md`, `factory-6min.md`, `factory-normal-saves.md`. How to find a Reset Instruction number after any change: `reset-instruction-numbers.md`.

**Credit:** the TASer **0xwas** made these parts of the 13:43 movie: the timing of the file select and name entry, the Bowser fight, and the way through Mario's house after it.

## Open
1. Disproof runs for the 13:43, 6:04 and 52 minute movies.
2. Credits warp from Tadpole Pond: NOT REAL YET, the check with a real Reset is unfinished.
3. Any console test. What a never-used slot holds on an original cartridge is unknown (`../hardware/README.md`).

## Dead or no gain
- Straight to the credits in one swap: none in 391 rooms. Cut save straight into an ending room: only 1B0, never moves on. Shortening the ending with buttons: DEAD, fixed 23,120 frames. One save doing the work of both: sum about 140 too high.
- 58:12.6 movie with a real save in any slot: fails 6 of 6. Also with FastPPU, FastDSP, FastCoprocessors off.
- 6:04 movie with other slot contents: fails (7 fills).
