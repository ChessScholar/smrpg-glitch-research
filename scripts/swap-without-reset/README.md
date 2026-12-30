# Swap without cutting a save: scripts

What came out: [docs/swap-without-reset/README.md](../../docs/swap-without-reset/README.md) and the full log [findings/swap-without-reset.md](../../findings/swap-without-reset.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [smrpg-hunt-nocorrupt](smrpg-hunt-nocorrupt/) | The big code reading: every writer of the Swap flag, event paths, Geno, interrupts, tables. Read the notes in `deep/` first |
| [swap-no-corruption-2026-12-25](swap-no-corruption-2026-12-25/) | Summary of that search |
| [swap-no-reset-2026-12-25](swap-no-reset-2026-12-25/) | Notes on who writes the flag |
| [swap-parked-flags-2026-12-25](swap-parked-flags-2026-12-25/) | Story flags parked during fights and menus |
| [no-bowser-swap-2026-12-25](no-bowser-swap-2026-12-25/) | Swap from files without Bowser, and the check of it |
| [early-swap-2026-12-24](early-swap-2026-12-24/) | First look at the Swap flag and the menu cursor |
| [early-swap-3members-2026-12-24](early-swap-3members-2026-12-24/) | Can Geno or Mallow be skipped so that Bowser joins third |
| [bowyer-trigger-2026-12-24](bowyer-trigger-2026-12-24/) | Getting past event 2448 in room 232 with buttons |
| [smrpg-hunt-field](smrpg-hunt-field/) | Long random search in the field: 142 million frames, no Swap |

## smrpg-hunt-nocorrupt
Notes: [deep/assumptions.md](smrpg-hunt-nocorrupt/deep/assumptions.md), [deep/engine.md](smrpg-hunt-nocorrupt/deep/engine.md), [deep/fightout.md](smrpg-hunt-nocorrupt/deep/fightout.md), [deep/geno.md](smrpg-hunt-nocorrupt/deep/geno.md), [deep/iram.md](smrpg-hunt-nocorrupt/deep/iram.md), [deep/irq.md](smrpg-hunt-nocorrupt/deep/irq.md), [deep/modules.md](smrpg-hunt-nocorrupt/deep/modules.md), [deep/lead-checks.md](smrpg-hunt-nocorrupt/deep/lead-checks.md), [deep/snapshot.md](smrpg-hunt-nocorrupt/deep/snapshot.md), [deep/store7f.md](smrpg-hunt-nocorrupt/deep/store7f.md), [deep/tables.md](smrpg-hunt-nocorrupt/deep/tables.md), [deep/rechecks.md](smrpg-hunt-nocorrupt/deep/rechecks.md), [deep/window.md](smrpg-hunt-nocorrupt/deep/window.md)

| File | What it does, in its own words |
|---|---|
| [anim7f.py](smrpg-hunt-nocorrupt/anim7f.py) | battle animation scripts: store commands whose target is bank 7F (type 2). Which addresses do they use, and do any hit the parked story flags (7F:6000-743F) or room ... |
| [anitrace.py](smrpg-hunt-nocorrupt/anitrace.py) | live check: in many fights, watch the script variables' target: record every change in 7F outside F800-F8FF and 0-4FFF, frame by frame, with specials and items used (Y / ... |
| [bak.py](smrpg-hunt-nocorrupt/bak.py) | While a fight runs the field memory (story flags included) is parked in WRAM 7F:5000-76EF. Does anything change it before it is copied back? |
| [bean1.py](smrpg-hunt-nocorrupt/bean1.py) | FORCED start only (warp): save 025 party, room 379 next to the guard. touch him with buttons, look at the fight menu |
| [bean2.py](smrpg-hunt-nocorrupt/bean2.py) | running from the beanstalk guard with buttons. result bit, is he gone, are the vines (objects 10,11) there, and after leaving and coming back |
| [bean4.py](smrpg-hunt-nocorrupt/bean4.py) | after running / after winning: where are the vines, can Mario climb to the next room? |
| [beetle.py](smrpg-hunt-nocorrupt/beetle.py) | FORCED (Beetle Mania flag $7062.3 set by hand), one emulator. Its exit jumps to C3:15CF and skips the menu list rebuild: does play change the list (091B-0924), cursor ... |
| [beetle2.py](smrpg-hunt-nocorrupt/beetle2.py) | FORCED flag, one emulator: play Beetle Mania to its end, leave it, and check that the X menu list, cursor and entries still match (its exit skips the rebuild) |
| [cart3.py](smrpg-hunt-nocorrupt/cart3.py) | FORCED full mine cart ride, live flags 40:3000-30FF before the ride against after it, and every change during it |
| [deep/assume_lib.py](smrpg-hunt-nocorrupt/deep/assume_lib.py) | shared helpers for assumptions.md (code reading only) |
| [deep/assume_map.py](smrpg-hunt-nocorrupt/deep/assume_map.py) | world map: every stop, its link bits, and every script command that sets each bit (decoded) plus raw byte hits |
| [deep/assume_reach.py](smrpg-hunt-nocorrupt/deep/assume_reach.py) | Flag-aware reachability, written from scratch (not graph.py). A branch that needs a story bit to be SET is only followed when some reached script can set that bit. |
| [deep/assume_reach2.py](smrpg-hunt-nocorrupt/deep/assume_reach2.py) | assume_reach with the shared inn event 273/289 made exact (event 289 picks the town by the current room, ops 0-4), and without the never-walked debug scripts |
| [deep/assume_special.py](smrpg-hunt-nocorrupt/deep/assume_special.py) | the shared decoder uses five US-only length exceptions on JP scripts: decode those scripts by the plain rule and list what was hidden |
| [deep/engine_cfg.py](smrpg-hunt-nocorrupt/deep/engine_cfg.py) | follows every event script byte by byte with the engine's own call / loop memory and reports odd states |
| [deep/engine_slots.py](smrpg-hunt-nocorrupt/deep/engine_slots.py) | which slot(s) each script can run in, then: does a script ever start something in its own slot and go on to a wait? |
| [deep/fightout_4a.py](smrpg-hunt-nocorrupt/deep/fightout_4a.py) | $4A (formation pick, jump index at C2:90E2, 3 entries) = $70A7 of the script thread when command 49 runs. |
| [deep/fightout_ai.py](smrpg-hunt-nocorrupt/deep/fightout_ai.py) | decoder for the 256 monster scripts (pointer table F9:30AA, two parts split by FF), lengths C2:B234 |
| [deep/fightout_mem.py](smrpg-hunt-nocorrupt/deep/fightout_mem.py) | walked animation commands that STORE to fixed 7E / 7F addresses (operand type 1 / 2), grouped by address |
| [deep/fightout_run.py](smrpg-hunt-nocorrupt/deep/fightout_run.py) | script fights that allow Run / See Ya (formation byte C2:9151 -> FA1E, low 2 bits, 3 = no run) and what the event does right after |
| [deep/fightout_sem.py](smrpg-hunt-nocorrupt/deep/fightout_sem.py) | scene semaphore bits 7E:E01C-E01F (saved with the game!): who clears, sets and waits, per battle event |
| [deep/fightout_walk.py](smrpg-hunt-nocorrupt/deep/fightout_walk.py) | run the animation walker (smrpg-hunt-bd) on JP and list item/coin/key commands and memory commands with bank 7F or 7E:E0xx targets |
| [deep/geno_jump.py](smrpg-hunt-nocorrupt/deep/geno_jump.py) | Paper jump: from standing on object A (cell,z,npc) can Mario get on object B. Units px. Sizes from DD:B800, boxes from C0:84DE, rise from C0:17FA (dz = v-4, v -= 8 ... |
| [deep/geno_locs.py](smrpg-hunt-nocorrupt/deep/geno_locs.py) | World map spots: links, the flag bit of each link, and which events set that bit. args: spot numbers |
| [deep/geno_step.py](smrpg-hunt-nocorrupt/deep/geno_step.py) | Rooms where standing on a fled enemy (its body height + 45 px jump) reaches floor cells a plain 45 px jump does not. |
| [deep/iram_groups.py](smrpg-hunt-nocorrupt/deep/iram_groups.py) | upper bound of sprite groups on one screen per room (body+split+shadow=3 per object, 1 per overlay), camera anywhere |
| [deep/iram_groups2.py](smrpg-hunt-nocorrupt/deep/iram_groups2.py) | upper bound of sprite groups on one screen per room (body+split+shadow=3 per object, 1 per overlay), camera anywhere |
| [deep/iram_map.py](smrpg-hunt-nocorrupt/deep/iram_map.py) | Cleaner code map: python iram_map.py sa1/scpu (manual jump table sizes, no guessed garbage) |
| [deep/iram_mapb.py](smrpg-hunt-nocorrupt/deep/iram_mapb.py) | Cleaner code map: python iram_map.py sa1/scpu (manual jump table sizes, no guessed garbage) |
| [deep/iram_storesb.py](smrpg-hunt-nocorrupt/deep/iram_storesb.py) | Map all SA-1 programs separately and list stores able to reach I-RAM $0032-$0037 |
| [deep/iram_tiles.py](smrpg-hunt-nocorrupt/deep/iram_tiles.py) | most tiles one sprite shape puts in one draw group (JP): group size field is 6 bits (C0:6DAB) |
| [deep/irq_c2walk.py](smrpg-hunt-nocorrupt/deep/irq_c2walk.py) | irq_c2walk.py: walk C2 code from the fight's interrupt handlers; list job posts, mailbox writes, and every store reached at interrupt time |
| [deep/irq_c3nmi.py](smrpg-hunt-nocorrupt/deep/irq_c3nmi.py) | irq_c3nmi.py: C3 menu interrupt handler (C3:00DF) and all tasks queued with 015B/018A; which reach the SA-1 job starter C3:0651, what they store |
| [deep/irq_entry.py](smrpg-hunt-nocorrupt/deep/irq_entry.py) | irq_entry.py: which outside entry points into bank C2 / C1 / FF post job 1 or use the $0800 wait, and do they install the pointers first |
| [deep/irq_posts.py](smrpg-hunt-nocorrupt/deep/irq_posts.py) | irq_posts.py: every byte match that writes the SA-1 mailbox ($3000), the vector block ($3004-$300F), $306E-$3077, $3098, $3060 or the CPU message registers |
| [deep/irq_race.py](smrpg-hunt-nocorrupt/deep/irq_race.py) | irq_race.py: what an out-of-range "random of 3" (0..99) picks as enemy attack number (AI command E0, C2:A42C) and where that number's script pointer leads |
| [deep/irq_shared.py](smrpg-hunt-nocorrupt/deep/irq_shared.py) | irq_shared.py: S-CPU fight code (bank C2, D=0) that uses the scratch the interrupt also changes: dp $40-$47, $80-$87 and the maths registers $4202-$4206, $4214-$4217 |
| [deep/irq_tasks.py](smrpg-hunt-nocorrupt/deep/irq_tasks.py) | irq_tasks.py: for each queued menu task: does every path clear its own slot (STZ/STY/STA $A0,x)? plus direct JSR callers of the task body, plus all stores that touch ... |
| [deep/irq_window.py](smrpg-hunt-nocorrupt/deep/irq_window.py) | irq_window.py: rough length of the unsafe window of one C2:B2C6 call (from after STA $44 at B2C8 to LDA $46 at B2D8), in CPU cycles, by following the straight path |
| [deep/modules_counters.py](smrpg-hunt-nocorrupt/deep/modules_counters.py) | modules_counters.py : every script command that adds to / subtracts from / stores a variable, by address (looking for counters with no cap) |
| [deep/modules_lib.py](smrpg-hunt-nocorrupt/deep/modules_lib.py) | own recursive descent for banks C2/C3/C9/FF (JP 1.0). State = (pc,m,x). JSR assumed to come back with its exit m/x if known, else caller m/x. |
| [deep/modules_sa1.py](smrpg-hunt-nocorrupt/deep/modules_sa1.py) | stores in the SA-1 parts of C3 (functions reached from JSR 0651 seeds), all modes except plain dp below 100h |
| [deep/modules_show.py](smrpg-hunt-nocorrupt/deep/modules_show.py) | modules_show.py START-END ... : prints mapped C3 code compactly with correct m/x; '*' = more than one m/x state |
| [deep/store7f_anim.py](smrpg-hunt-nocorrupt/deep/store7f_anim.py) | store7f: battle animation commands that store through [$EA] (C2:29A6). Uses the real dispatch table C2:0D31 (JMP ($0D31,X) after C2:0C43). |
| [deep/store7f_cells.py](smrpg-hunt-nocorrupt/deep/store7f_cells.py) | exact reach of C9:6CBC (exits) and C9:6DFA (event triggers): list 7F:F400 + 6n, cell marks 7F:D200 + X and 7F:E300 + X |
| [deep/store7f_credits.py](smrpg-hunt-nocorrupt/deep/store7f_credits.py) | store7f: unpacked sizes of the blocks that FF:A57A unpacks to work RAM (stores FF:A5CB / A61A). Exact copy of FF:A57A-A637 (size only). |
| [deep/store7f_nmi.py](smrpg-hunt-nocorrupt/deep/store7f_nmi.py) | store7f: which fight / credits / menu interrupt handlers (pointers 306E 3070 3072 3076) does the main-processor code map cover? |
| [deep/store7f_sizes.py](smrpg-hunt-nocorrupt/deep/store7f_sizes.py) | every packed block the field and fights can ask for: unpacked size, and where the last byte lands. C0:F7AC has no end check. |
| [deep/store7f_unpack.py](smrpg-hunt-nocorrupt/deep/store7f_unpack.py) | the game's unpacker C0:F782 / F7AC in Python, exact to the opcode handlers F7CB-FBCA. returns the bytes written (addresses count up from the start) |
| [deep/tables_edges.py](smrpg-hunt-nocorrupt/deep/tables_edges.py) | do any tile or solidity mods write outside their map? layer maps 7F:0000 / 2000 (2 bytes a cell) / 4000 (1 byte), solidity 7F:B000-D0C1 |
| [deep/tables_flags.py](smrpg-hunt-nocorrupt/deep/tables_flags.py) | totals behind the saved bit fields 40:2D20 (object shown), 3D80 (box taken), 3DA0 (tile mods), 3DB0 (solidity mods) |
| [deep/tables_molds.py](smrpg-hunt-nocorrupt/deep/tables_molds.py) | how many hardware sprites one sprite picture (mold) puts in ONE draw group. |
| [deep/tables_rooms.py](smrpg-hunt-nocorrupt/deep/tables_rooms.py) | per-room sizes of lists filled at room load (JP ROM data) |
| [deep/tables_slots.py](smrpg-hunt-nocorrupt/deep/tables_slots.py) | sprite picture slots per room: simulate C0:8FA0 + C0:8EBC. address = 40:4000 + slot*40h, picture memory ends at 40:7FFF |
| [deep/tables_sprites.py](smrpg-hunt-nocorrupt/deep/tables_sprites.py) | distinct sprite numbers per room = entries in the sprite list I-RAM $3490 + 12*n, count $3102 (C0:9C4A), 52 fit before the SA-1 stack page |
| [deep/tables_stores.py](smrpg-hunt-nocorrupt/deep/tables_stores.py) | every indexed / pointer store and block move in the clean code map (trace.pk made by tables_trace.py) |
| [deep/tables_tilemods.py](smrpg-hunt-nocorrupt/deep/tables_tilemods.py) | volume of tile changes a script can queue in one frame (queue 7E:9000, data 7E:A000, records 7E:8000) |
| [deep/tables_trace.py](smrpg-hunt-nocorrupt/deep/tables_trace.py) | clean recursive disassembly of the JP field code (banks C0, C4, C9, DD) from the real entry points only. |
| [deep/window_dis.py](smrpg-hunt-nocorrupt/deep/window_dis.py) | flow-aware 65816 disassembler: python window_dis.py C0084D[:mx][,C0...] [--deep N] : follows branches inside one routine, tracks SEP/REP |
| [deep/window_exits.py](smrpg-hunt-nocorrupt/deep/window_exits.py) | count the entries per room as C9:6CBC builds them (6 bytes each at 7F:F400) and bound the tile index into 7F:D200/E300 |
| [deep/window_pal.py](smrpg-hunt-nocorrupt/deep/window_pal.py) | event commands 88/89 (add an upload effect / palette effect, no cap): who uses them, and how full each room's own lists are |
| [deep/window_walk.py](smrpg-hunt-nocorrupt/deep/window_walk.py) | abstract walk of S-CPU field code: tracks m, x, data bank, small constant stack. Reports stores by bank. |
| [force56.py](smrpg-hunt-nocorrupt/force56.py) | FORCED: does an object command aimed at object number 56 (38 hex) really write the Swap byte 40:3062? event patched in emulator ROM memory; control = number 0x15 |
| [govr.py](smrpg-hunt-nocorrupt/govr.py) | FORCED, one emulator: Game Over with "never saved" (40:07FE = FF) while the Swap flag is on. What are the flag and party afterwards, through title and New Game? |
| [item29.py](smrpg-hunt-nocorrupt/item29.py) | save 029: replay the random presses used after the hidden code and log each change of item bytes; control = same presses without the code |
| [longend.py](smrpg-hunt-nocorrupt/longend.py) | FORCED: the 61 packs that never ended before. Enemies held at 1 HP, party held at full HP, attack only, until the fight ends. part i of 2 |
| [longend2.py](smrpg-hunt-nocorrupt/longend2.py) | FORCED: the packs still running after longend.py, now with specials and attacks mixed, enemies held at 1 HP, party HP and FP held full. part i of 3; part 2 also rechecks ... |
| [lossscan.py](smrpg-hunt-nocorrupt/lossscan.py) | static: every script fight (4A pack / 49), and what the script does on a LOSS and on a RUN. A path that never tests the bit and carries on = lost or ran counts as won. |
| [lr.py](smrpg-hunt-nocorrupt/lr.py) | do opposite directions together (Left+Right, Up+Down) or three or four at once do anything normal directions can't? buttons only, plain saves |
| [map59.py](smrpg-hunt-nocorrupt/map59.py) | buttons only, one emulator: World Map from the X menu after the hidden code (leaves $59 = 3) against the same without the code |
| [mapbm.py](smrpg-hunt-nocorrupt/mapbm.py) | one emulator, buttons only: which menu variables (7E:0900-09FF) differ after a visit to the World Map or Beetle Mania from the X menu (their exits skip the list rebuild ... |
| [park.py](smrpg-hunt-nocorrupt/park.py) | FORCED: in a fight, set the Swap bit in the parked copy (7F:7062). Does it come back as the live flag after the fight? Control: no poke. |
| [park2.py](smrpg-hunt-nocorrupt/park2.py) | FORCED: Swap bit set in the parked copy during a fight, more start states. Reads the live flag right after the fight and again later. |
| [park3.py](smrpg-hunt-nocorrupt/park3.py) | FORCED, one emulator: the two states where the parked flag did not carry over. Log every change of module, room, live flag, parked flag, party HP. |
| [pit0.py](smrpg-hunt-nocorrupt/pit0.py) | FORCED position only: save 005 (Mario + Mallow, room 301), Mario put on the pipe top, tap Down, then room 401 by normal play. saves the start state for the pit search |
| [pit11.py](smrpg-hunt-nocorrupt/pit11.py) | second and later bounces on the trampoline (event 1819 already used): height, in-air bit $200C.6, control, thread |
| [port1.py](smrpg-hunt-nocorrupt/port1.py) | FORCED start: save 019 party (before the portrait room?) warped to room 195, HP set to 1, wrong portrait, then lose the fight with buttons (defend only) |
| [race.py](smrpg-hunt-nocorrupt/race.py) | where is the main fight code when the frame interrupt hits? log the interrupted address each frame (hook in the emulator's ROM copy, free space C2:FA00; log goes to ... |
| [rd.py](smrpg-hunt-nocorrupt/rd.py) | recursive-descent disassembly of the JP ROM with M/X/DB tracking; lists every store that could reach BW-RAM 40:2000-3FFF |
| [stuck.py](smrpg-hunt-nocorrupt/stuck.py) | FORCED: why do these packs not end? run each with strong stats and natural enemy HP, list who is alive, picture at the end. args: seed frames packs... |
| [stuck3.py](smrpg-hunt-nocorrupt/stuck3.py) | FORCED: finish the packs that never ended, with Mario, Geno, Mallow and only their hit-all specials (specials also kill the 0 HP skeletons). args: seed cap packs |
| [tabback.py](smrpg-hunt-nocorrupt/tabback.py) | one emulator: is the room table put back after the X menu and after a fight? |
| [tabwatch.py](smrpg-hunt-nocorrupt/tabwatch.py) | one emulator: does anything in normal play change the room-number table (7E:3000-37FF)? it decides which bits "object is here" commands touch |
| [trace56.py](smrpg-hunt-nocorrupt/trace56.py) | follow every event script and report which values can sit in the object-number bytes $70A8-$70AB when a command is aimed through them. |
| [wed2.py](smrpg-hunt-nocorrupt/wed2.py) | from the state after the scene: walk everywhere near Peach's leftover object and press A in 4 directions; list every script that starts |
| [wm.py](smrpg-hunt-nocorrupt/wm.py) | world-map bits, party commands and who opens which level. US by default. |
| [wmx.py](smrpg-hunt-nocorrupt/wmx.py) | world map: does X (or anything held with X) open a menu? out to the map by placing Mario on an exit strip (FORCED position), then buttons only |

No description inside, mostly helpers (see the notes): `absfind.py`, `ctx.py`, `da.py`, `deep/geno_find.py`, `deep/geno_inn.py`, `deep/geno_map.py`, `deep/geno_path.py`, `deep/iram_listb.py`, `deep/modules_c3map.py`, `deep/modules_stores.py`, `port2.py`, `rd2.py`, `sort29.py`, `tutdec.py`.

## swap-no-corruption-2026-12-25
Notes: [NOTES.md](swap-no-corruption-2026-12-25/NOTES.md)

## swap-no-reset-2026-12-25
Notes: [NOTES.md](swap-no-reset-2026-12-25/NOTES.md)

## swap-parked-flags-2026-12-25
Notes: [NOTES.md](swap-parked-flags-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [boss2.py](swap-parked-flags-2026-12-25/boss2.py) | FORCED second pass on the 61 packs that outlasted packs.py: Swap bit cleared, normal enemy HP, new random menu choices; then enemies to 1 HP, and compare the flags after ... |
| [endcheck.py](swap-parked-flags-2026-12-25/endcheck.py) | FORCED packs that end quickly, Swap bit cleared: flags 7040-709F after the fight vs before. First run is a positive control (bit set by hand mid-fight, must be reported). |
| [menu28.py](swap-parked-flags-2026-12-25/menu28.py) | replay of the room-table oddity: random menu runs from save 028 (and controls). Watches live 7E:3000-3FFF, parked 7F:5000-5FFF, and compares both after closing. |
| [packs.py](swap-parked-flags-2026-12-25/packs.py) | FORCED: start any battle pack by patching event 3126 in the emulator's ROM memory, watch the parked block 7F:5000-76EF every sampled frame. |
| [seq.py](swap-parked-flags-2026-12-25/seq.py) | FORCED: run event commands 4E n / 4F n / FD 4D n from save 025 with the Swap bit cleared first; watch the live story flags 40:3040-309F every sample |
| [tabreplay.py](swap-parked-flags-2026-12-25/tabreplay.py) | exact replay of tabwatch.py (seed 77) up to save 028, then follow the change: who, parked copy, and state after leaving the menu |

## no-bowser-swap-2026-12-25
Notes: [NOTES.md](no-bowser-swap-2026-12-25/NOTES.md), [disproof-check/NOTES.md](no-bowser-swap-2026-12-25/disproof-check/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [back.py](no-bowser-swap-2026-12-25/back.py) | part B party (Bowser just joined) walks from Booster Tower back to the Moleville inn, buttons only. usage: back.py TAG |
| [disproof-check/mkmap.py](no-bowser-swap-2026-12-25/disproof-check/mkmap.py) | floor map of the rooms on the route -> Lua tables (static ROM data only) |
| [disproof-check/ns.lua](no-bowser-swap-2026-12-25/disproof-check/ns.lua) | Factory skip without a post-Bowser save: walker and steps. Buttons only, unless a function says otherwise |
| [disproof-check/run.sh](no-bowser-swap-2026-12-25/disproof-check/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |
| [disproof-check/start.sh](no-bowser-swap-2026-12-25/disproof-check/start.sh) | start.sh jp/us card : close the test emulator, put the card file in its save folder, start again |
| [ffswap.py](no-bowser-swap-2026-12-25/ffswap.py) | swap from the blank-slot file, buttons only: pick member (0 Mario row, 1 Mallow row), Right, Down x n, A, B, B. usage: ffswap.py TAG SAVE |
| [ffuse.py](no-bowser-swap-2026-12-25/ffuse.py) | from the loaded blank-slot file: do the usual swap (buttons), close, walk out, look at the world map |
| [fx.py](no-bowser-swap-2026-12-25/fx.py) | fields of a room that lead somewhere (scripts with a room change or map command). usage: fx.py room... |
| [joinlog.py](no-bowser-swap-2026-12-25/joinlog.py) | Bowser's join scene with a chosen party (party list FORCED, everything after is buttons). args: tag, members e.g. 043 |
| [joinmix.py](no-bowser-swap-2026-12-25/joinmix.py) | Bowser's join scene with a chosen party (party list FORCED, everything after is buttons). args: tag, members e.g. 043 |
| [late.py](no-bowser-swap-2026-12-25/late.py) | enter map spots of the blank-slot file. usage: late.py TAG spot... |
| [mix1.py](no-bowser-swap-2026-12-25/mix1.py) | join two button-made saves at a cut, put them in slot 1 of an empty card, power on, load with buttons. usage: mix1.py TAG NEW WN OLD WO CUT(hex) |
| [mixff.py](no-bowser-swap-2026-12-25/mixff.py) | button-made early save cut short over an all-FF slot. usage: mixff.py TAG SAVE |
| [mk.py](no-bowser-swap-2026-12-25/mk.py) | Make real saves with buttons from preset states, at many waits before the hop. usage: mk.py TAG save:maxwait ... -> out/mk_TAG.pkl {save:{wait:2046 bytes}} |
| [n3.py](no-bowser-swap-2026-12-25/n3.py) | like n2, but fights are fought by pressing A, then the walk goes on. usage: n3.py TAG IN OUT cells... (x,y/x,y) |
| [pairs.py](no-bowser-swap-2026-12-25/pairs.py) | early file (1-2 members) saved over a later file without Bowser: cuts between the party list and the first story byte that matters |
| [skip.py](no-bowser-swap-2026-12-25/skip.py) | part B party: Moleville inn, the two swaps from SWAP_STORY_SKIP_RESULT.md, then the walk to the Keep and Factory. buttons only. usage: skip.py TAG [noswap] |
| [skip2.py](no-bowser-swap-2026-12-25/skip2.py) | after the two swaps: out of Moleville, Rose Town in and out, on to the Keep and Factory. buttons only. usage: skip2.py TAG [ctl] |
| [slotchk.py](no-bowser-swap-2026-12-25/slotchk.py) | did anything write to the save slots (bank 40 0000-1FFF) between two states of the same run? |
| [sram_ops.py](no-bowser-swap-2026-12-25/sram_ops.py) | all bank C3 code that can touch bank 40 slots by any route: long loads/stores, block moves, indirect-long with bank byte 40, PHA/PLB with 40 |
| [t2.py](no-bowser-swap-2026-12-25/t2.py) | later file (015, party of 3) walks to Midas River room L67 with buttons. usage: t2.py TAG STATE_IN |
| [t3.py](no-bowser-swap-2026-12-25/t3.py) | early party (008) leaves L67 by the map and comes back in, so both files start the walk at the same spot |
| [win10.py](no-bowser-swap-2026-12-25/win10.py) | same pairs, any item or coin change allowed: longest stretch of equal bytes, and the sum change needed before it |
| [win9.py](no-bowser-swap-2026-12-25/win9.py) | all pairs of button-made saves: longest stretch of cuts that passes the checksum, party from the new file, story flags the route needs from the old |

## early-swap-2026-12-24
| File | What it does, in its own words |
|---|---|
| [cur.py](early-swap-2026-12-24/cur.py) | every bank C3 write to the main menu cursor 0928, entry count 091B, list 091C-0924 |
| [dyn.py](early-swap-2026-12-24/dyn.py) | where the set-flag-by-number scripts get their number: all writers of the source variable, US |
| [forced1.py](early-swap-2026-12-24/forced1.py) | FORCED: set $7062.2 by edit in early states (party 1-3), open the swap screen with buttons, hold Down in the right column |
| [forced2.py](early-swap-2026-12-24/forced2.py) | FORCED unlock ($7062.2), then buttons only: swap party slot 3 (left column, row 1) with an out-of-range byte holding 1 (Peach) or 2 (Bowser) |
| [listmash.py](early-swap-2026-12-24/listmash.py) | No edits: random buttons in the pause menu (all submenus) from early saves. Does anything change the main list 091C-0924 or count 091B, push the cursor past the count ... |
| [menus.py](early-swap-2026-12-24/menus.py) | every script command that opens a menu: 4F xx and FD 4C xx (tutorials), per ROM |
| [refs.py](early-swap-2026-12-24/refs.py) | every code reference in the program banks to the swap flag byte (40:3062 = field $7062), by raw byte search |
| [rt.py](early-swap-2026-12-24/rt.py) | who is in the party at each join, and which rooms use the scripts that set $7043.0 in room 202 / arm event 1331 |
| [tutmash.py](early-swap-2026-12-24/tutmash.py) | FORCED: ROM copy where X opens the pause menu in tutorial mode n (patch at C3:156D). Random buttons; does the main cursor leave the list, or land on entry 7 (swap)? |
| [who.py](early-swap-2026-12-24/who.py) | other users of the swap screen entry (6170 US / JP from the dispatch table), and rooms using the set-flag-by-number events |

No description inside, mostly helpers: `ctx.py`.

## early-swap-3members-2026-12-24
| File | What it does, in its own words |
|---|---|
| [callers2.py](early-swap-3members-2026-12-24/callers2.py) | every place an event number appears as an argument |
| [cross1.py](early-swap-3members-2026-12-24/cross1.py) | is the ev2448 trigger jumpable? trace from the L232 arrival point. arg: tag |
| [entry.py](early-swap-3members-2026-12-24/entry.py) | hold a direction through the L230->L232 warp and log when Mario first moves, script flags, and whether ev2448 starts |
| [fadeobs.py](early-swap-3members-2026-12-24/fadeobs.py) | menu open/close at the L232 arrival point: which frames can Mario move, and what are 178/180 then |
| [fuzz232.py](early-swap-3members-2026-12-24/fuzz232.py) | random buttons from the L232 arrival point. Oracle: Mario inside the ev2448 trigger cells for more than 2 frames, or past them, with no script running. args: tag seconds ... |
| [g.py](early-swap-3members-2026-12-24/g.py) | compact gate view. g.py [US/JP] e1331 L232 ... events: only flags, branches, fights, warps, party, sub-events. levels: exits, fields, NPC events |
| [graph.py](early-swap-3members-2026-12-24/graph.py) | Over-generous reachability: every exit, every warp in any event a room can run (conditions ignored), world map paths once some reachable event sets the bit. |
| [into232.py](early-swap-3members-2026-12-24/into232.py) | FORCED setup: from save 10 into L230 by its own exit data, set 7045.4, stand on the ev2433 field -> L232. Saves out/&lt;tag>_L232.st the first frame Mario can move. |
| [join.py](early-swap-3members-2026-12-24/join.py) | FORCED party + room: does event 1331 work with 2 or 3 members, and does the swap screen then break with buttons only? args: tag |
| [join2.py](early-swap-3members-2026-12-24/join2.py) | Bowser's join scene with a chosen party (party list FORCED, everything after is buttons). args: tag, members e.g. 043 |
| [l202b.py](early-swap-3members-2026-12-24/l202b.py) | FORCED: from save 15 use L202's own map exit record to stand on Booster Tower on the world map, then A (event 3855) -> L202 (2,120). args: tag |
| [menu1.py](early-swap-3members-2026-12-24/menu1.py) | X pressed around the frame a trigger fires. mode a: L232 ev2448. mode b: L230 ev2433 (warp). args: tag mode |
| [step0.py](early-swap-3members-2026-12-24/step0.py) | FORCED: is anything behind the ev2448 trigger worth reaching? args: tag |
| [step0b.py](early-swap-3members-2026-12-24/step0b.py) | from the world map after the far exit: which spots can be walked to and entered? args: tag |

## bowyer-trigger-2026-12-24
| File | What it does, in its own words |
|---|---|
| [alarmtest.py](bowyer-trigger-2026-12-24/alarmtest.py) | positive control (FORCED): Mario placed just past the trigger must raise the alarm, and must be free to move |
| [arrive.py](bowyer-trigger-2026-12-24/arrive.py) | step 3. L230 -> L232 through event 2433 with buttons held. FORCED: maze flag $7045.4 and the spot below the warp in L230. args: tag slot shard nshards seconds |
| [ends.py](bowyer-trigger-2026-12-24/ends.py) | where do runs that end with no script stand? holds of 100 frames from real arrival, no position edits after the state |
| [fuzz232b.py](bowyer-trigger-2026-12-24/fuzz232b.py) | step 4: random buttons from the free arrival point. Alarm: room 232, no script running, cell outside the 4 arrival + 2 trigger cells (and not (16,37)), or a party ... |
| [trigmap.py](bowyer-trigger-2026-12-24/trigmap.py) | FORCED positions: which script fires at each spot (2 px grid), standing still 4 frames; and where Mario really got to free in a sweep of holds from the arrival point |
| [walls3.py](bowyer-trigger-2026-12-24/walls3.py) | step 2, full set, no repeated frames: every reachable spot x 8 directions x walk/run/run+jump at 0,4,8 (45 frames). Jump runs branch off the run; a run ends early once ... |

No description inside, mostly helpers: `common.py`.

## smrpg-hunt-field
| File | What it does, in its own words |
|---|---|
| [field.py](smrpg-hunt-field/field.py) | field.py STATE SEED SECONDS [--strong] [--bot mix/wild/normal] : random normal play (walking, jumping, talking, menus, fights) on JP 1.0 with alarms for near misses. ... |
| [mkstart.py](smrpg-hunt-field/mkstart.py) | mkstart.py [rooms] : start points inside chosen rooms. From a plain save, one real door is given another target room in emulator ROM and Mario is put on it; the room ... |
| [mktables.py](smrpg-hunt-field/mktables.py) | mktables.py : per room (JP 1.0) which events can run there, which story bits those events can write, where the room can lead, and whether someone can join. Run from ... |
| [night.py](smrpg-hunt-field/night.py) | night.py HOURS [SLICE_SECONDS] [WAIT_PID] : long search. Goes round all start points (plain saves 000-015 from before Bowser, and the room start points), a new seed each ... |
| [plant.py](smrpg-hunt-field/plant.py) | plant.py : FORCED faults, to prove the alarms work. Save 002 (Bandit's Way) with a boosted party. Each fault runs in its own copy of the same moment. |

No description inside, mostly helpers: `look.py`.
