# BizHawk bot: scripts

What came out: the log [findings/general-hunt.md](../../findings/general-hunt.md). How to run these: [../README.md](../README.md).

Plays the game with several BizHawk copies, learns walkable spots and searches rooms. `core.lua` holds the memory and button helpers, `nav.lua` the path finding. `analysis/` holds the static maps, clip targets and event dataflow.

Notes: [analysis/README.md](analysis/README.md), [analysis/TEST_RUN_2026-12-04.md](analysis/TEST_RUN_2026-12-04.md)

| File | What it does, in its own words |
|---|---|
| [analysis/oracle.lua](analysis/oracle.lua) | oracle.lua : room-independent position oracle for SMRPG (US and the JP bot ROM; the tile table, |
| [analysis/tools/analyze_events.py](analysis/tools/analyze_events.py) | Event dataflow analysis: warps, wrong-warp selectors, stale scratch reads, entrance-event skips. Usage: python3 -I analyze_events.py ROM NAMES CACHE OUTDIR |
| [analysis/tools/lunar_emu.py](analysis/tools/lunar_emu.py) | Run Lunar Compress.dll's LunarDecompress (format 3 = SMRPG) under Unicorn. Usage as module: LunarEmu(dll_path).decompress(rom_bytes, offset, max_size) -> bytes The DLL ... |
| [analysis/tools/make_tt.py](analysis/tools/make_tt.py) | Build analysis/tt_targets.lua (target-test data) and pick scratch-persistence test transitions. |
| [analysis/tools/regions.py](analysis/tools/regions.py) | Per-level walkable-region graph from the ROM solidity maps, and ranked clip targets. Model (approximate, calibrated on level 177 dt2 data and the door RAM dumps; v2 ... |
| [analysis/tools/smrpg_text.py](analysis/tools/smrpg_text.py) | SMRPG (US) dialogue decoder, from Lazy Shell's Dialogue/DTE/TextHelper code. |
| [analysis/tt.lua](analysis/tt.lua) | tt.lua : run the static targets from analysis\tt_targets.lua on the bot cluster. |
| [battle.lua](battle.lua) | battle.lua : battle policy v0 (requires core.lua) |
| [ckpt.lua](ckpt.lua) | ckpt.lua : load a 2019 practice .srm into the bot's JP ROM, boot to control, record + save state. |
| [core.lua](core.lua) | core.lua : SMRPG (US) bot core for BizHawk 2.11 (bsnes SA-1). Shared by the main instance and the workers. |
| [doortest.lua](doortest.lua) | doortest.lua : Sunken Ship password door (room 177 = $0B1) clip search. Needs core.lua + nav.lua. |
| [gx.lua](gx.lua) | gx.lua : generic Go-Explore search for SMRPG movement exploits (needs core.lua). Used by the Kero->Land's End test. |
| [harvest.lua](harvest.lua) | harvest.lua : replay ChessScholar's movie (JP ROM, bsnes) from power-on and record everything the bot can learn from. |
| [nav.lua](nav.lua) | nav.lua : learning navigator (generalized from the Croco lab). Requires core.lua. |
| [node.lua](node.lua) | node.lua : one BizHawk instance of the SMRPG bot ("main" or worker "wN"). |
| [progress.lua](progress.lua) | progress.lua : generic "make story progress" driver (main instance). Requires core/nav/battle/run. |
| [replay.lua](replay.lua) | replay.lua : drive the emulator with ChessScholar's movie inputs from any harvested state. |
| [run.lua](run.lua) | run.lua : main routines (main instance only). Requires core/nav/battle. |
| [scan.lua](scan.lua) | scan.lua : replay a slice of ChessScholar's movie from a harvested state and log per-frame detail (parallel-friendly). |
| [segments.lua](segments.lua) | segments.lua : generated from the 55 checkpoint saves. |
