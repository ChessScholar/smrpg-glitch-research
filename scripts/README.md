# Scripts

Pick a topic. Each page lists its scripts with one line on what each does, and links to the result.

| Topic | Scripts for | Result |
|---|---|---|
| [save-cut](save-cut/README.md) | Cutting a save with Reset, pairs of saves, calculator | [docs](../docs/save-cut/README.md) |
| [by-hand](by-hand/README.md) | Swap by hand: odds, whole rounds, reading a save file | [docs](../docs/by-hand/README.md) |
| [camera-and-box](camera-and-box/README.md) | Same camera and box height at the save boxes | [docs](../docs/camera-and-box/README.md) |
| [dupes-and-party](dupes-and-party/README.md) | Copied items, two Marios, party of 6, fake member | [docs](../docs/dupes-and-party/README.md) |
| [swap-without-reset](swap-without-reset/README.md) | Every way to Swap that doesn't cut a save | [docs](../docs/swap-without-reset/README.md) |
| [swap-cursor](swap-cursor/README.md) | What the endless cursor writes, story flags, ending | [docs](../docs/save-cut/swap-cursor.md) |
| [early-warps](early-warps/README.md) | Kero Sewers cut, mixed room numbers | [docs](../docs/early-warps/README.md) |
| [tas](tas/README.md) | Building and checking the movies | [docs](../docs/tas/README.md) |
| [ace](ace/README.md) | Running our own code (FORCED) | [docs](../docs/ace/README.md) |
| [general](general/README.md) | The first rounds of ideas, nearly all dead ends | [docs](../docs/general/closed-ideas.md) |
| [fuzzer](fuzzer/README.md) | Random button testing | [log](../findings/fuzzer.md) |
| [bot](bot/README.md) | The BizHawk bot that plays and searches | [log](../findings/general-hunt.md) |
| [shared](shared/README.md) | Files that several tests use | |
| [lua](lua/) | [find_reset.lua](lua/find_reset.lua): finds the Reset Instruction number for any movie. [probes](lua/probes/README.md): 17 small tests from early December | |

The notes name a **working folder**, for example `swap-by-hand` or `smrpg-hunt-twomario`. It has the same name here, inside its topic.

## What runs right away
| File | Needs |
|---|---|
| [../tools/cut_window.py](../tools/cut_window.py) | Python, two save files |
| [by-hand/swap-read-save-file/read_save.py](by-hand/swap-read-save-file/read_save.py) | Python, copied save files |
| [lua/find_reset.lua](lua/find_reset.lua) | BizHawk and a movie |

## Running the others
They expect one work folder with a sub-folder per test, because each test used its own emulator copy.

1. `python scripts/setup_workspace.py C:\SMRPG` (any folder you like). It puts every file in its place and writes your folder into the scripts. [WORKSPACE.tsv](WORKSPACE.tsv) lists the places.
2. Put your own game into that folder: `jp.sfc`, and `us.sfc` for the few US tests ([checksums](../HOW_TO_RERUN.md)).
3. **Snes9x tests (.py):** put the Snes9x libretro core there as `snes9x_libretro.dll`. The settings are in `paths.py`. Tests without a `paths.py` want `jp.sfc`, the core and an empty `sys`, `st` and `out` folder in their own folder.
4. **BizHawk tests (.lua, run.sh):** want their own BizHawk copy in `bizhawk` inside their folder.
5. Save files go into `saves`, start states come from `smrpg-glitch-fuzzer/scripts/mkstates.py`.

## Not tested again after cleaning
Folder names, the game path and the author name were changed for this repository, `paths.py` was rewritten, and double copies were merged. After that **every file was only checked for correct syntax and for missing helper files. None of the game tests was run again.** If one fails, look at the paths first and then [open an issue](../../../issues).

## Not here
- **The game and tables made from it.** `maps.lua` and `maps2.lua` (floor maps) are made from your game by `mkmap.py` and `mkfl.py`, `world_us.lua` and the clip targets by the tools in `bot/analysis/tools`. `opcode_descriptions.txt` and `names.json` come from the Lazy Shell editor (its lists of event commands and names).
- **Save files and save states**, the numbered practice saves included.
- **Some files with inputs by the TASer 0xwas**: the script that put the 13:43.6 credits movie together (the movie itself is in [movies/](../movies/README.md)), the test at the lowest box height, and the replay of that movie in Snes9x.
- About 3,000 other files: older versions, one-off tests without a result, raw output and logs. Need one? [Open an issue](../../../issues) and name the folder.
