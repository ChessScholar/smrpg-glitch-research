# Files that several tests use

Each file is kept once here. `setup_workspace.py` copies it next to every script that needs it. A name with `__2` or `__3` is another version of the same file, and gets its normal name back when it is copied.

| File | What it does, in its own words |
|---|---|
| [acc.py](acc.py) | rooms and unconditional-ish events reachable from the card's map stops, no new map paths |
| [b2.py](b2.py) | No description inside |
| [base.py](base.py) | Snes9x with its own save memory; plays the frames of a BizHawk movie |
| [base__2.py](base__2.py) | Snes9x with its own save memory; plays the frames of a BizHawk movie |
| [cam.py](cam.py) | cam.py : save box camera lab. boxes, loading a room, holds in one direction until Mario stops, jump into the box |
| [cam3h.py](cam3h.py) | No description inside |
| [chain.py](chain.py) | No description inside |
| [chk.lua](chk.lua) | checker's own helpers (the walking functions come from the claim's early.lua) |
| [d65.py](d65.py) | 65816 disassembler |
| [explore.py](explore.py) | BFS over positions with the real emulator: finds a button walk to a new room or script. usage: explore.py state out [max] |
| [ff.py](ff.py) | No description inside |
| [fm.py](fm.py) | Helpers for tests with the Swap cursor |
| [fs.py](fs.py) | No description inside |
| [geno.lua](geno.lua) | MODE: 'run' contiguous reset at RI ; 'scan' maps edges ; WO WN waits ; K1 K2 slot keys |
| [h.py](h.py) | Helper functions for whole rounds |
| [hook.py](hook.py) | Resets in the middle of a frame |
| [lab.py](lab.py) | Short names on top of rx.py: game, state, position, room, party |
| [lab__2.py](lab__2.py) | Short names on top of rx.py: game, state, position, room, party |
| [lab__3.py](lab__3.py) | Short names on top of rx.py: game, state, position, room, party |
| [loadlab.py](loadlab.py) | loadlab.py : load any made-up save file fast. A state sits on file select (slot 1 picked, sums already checked), the slot is overwritten in memory, A is pressed. FORCED ... |
| [m2.py](m2.py) | No description inside |
| [mk.py](mk.py) | No description inside |
| [nav.py](nav.py) | Walks through rooms and shops with buttons |
| [nav__2.py](nav__2.py) | Walks through rooms and shops with buttons |
| [nav__3.py](nav__3.py) | Walks through rooms and shops with buttons |
| [paths.py](paths.py) | **Settings:** where the game files, the emulator core and the save states are |
| [r1.py](r1.py) | No description inside |
| [repl.lua](repl.lua) | Runs Lua command files inside BizHawk |
| [rx.py](rx.py) | Controls Snes9x: load the game, press buttons, step frames, save states, Reset, read memory, screenshots |
| [rx__2.py](rx__2.py) | Controls Snes9x: load the game, press buttons, step frames, save states, Reset, read memory, screenshots |
| [rx__3.py](rx__3.py) | Controls Snes9x: load the game, press buttons, step frames, save states, Reset, read memory, screenshots |
| [s2.py](s2.py) | s2.py ROOM.. : hold-until-Mario-stops routes to the save box, for three kinds of start: L = file loaded at this box with any camera, D = coming in through a door, W = ... |
| [scan.py](scan.py) | No description inside |
| [shop.py](shop.py) | Shop trades with buttons |
| [sl.py](sl.py) | No description inside |
| [smrpg_events.py](smrpg_events.py) | Reads event scripts from your ROM |
| [smrpg_static.py](smrpg_static.py) | Reads rooms, exits, triggers and floor maps from your ROM |
| [swap2.lua](swap2.lua) | No description inside |
| [v.py](v.py) | v.py ROOM MODE ROUTE DIR [N] [run] : human-like test of one route, with a real save each time. uneven holds, gaps or 1-3 frame overlaps between directions, random press ... |
| [walk.py](walk.py) | No description inside |
| [wm.py](wm.py) | world-map bits, party commands and who opens which level. US by default. |
