# Cutting a save with Reset: scripts

What came out: [docs/save-cut/README.md](../../docs/save-cut/README.md) and the full log [findings/save-cut.md](../../findings/save-cut.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [save-reset](save-reset/) | First tests of a mixed save: join two saves at every byte and see which ones load |
| [boot-test](boot-test/) | Loads half-written saves in Snes9x and tries Swap, the maze exit and the world map from them |
| [real-reset](real-reset/) | The first real Reset inside a frame that made a working mixed save (BizHawk) |
| [easier-setups](easier-setups/) | Search for earlier or easier pairs of saves |
| [two-resets-2026-12-25](two-resets-2026-12-25/) | Two Resets in a row, and a ranking of all one-Reset pairs |
| [never-used-slot-2026-12-25](never-used-slot-2026-12-25/) | Swap from a slot that was never used (all FF) |
| [no-bowser-loop](no-bowser-loop/) | Collecting the same early rewards again with a cut save, and the check of it |
| [reset-window-2026-12-25](reset-window-2026-12-25/) | Can the time window be made longer: copy speed, HDMA, which flags lie in between |
| [smrpg-save-lookup](smrpg-save-lookup/) | Ranks every ordered pair of the 55 practice saves, with shop trades. Its 125s for 012 to 014 over 016 are wrong, see docs/save-cut/pair-search.md |
| [smrpg-calculator](smrpg-calculator/) | Code behind the save corruption calculator, and its checks. The page itself is not here because it holds data from the practice saves |
| [smrpg-second-emulator](smrpg-second-emulator/) | The Mario's Pad cut repeated in Snes9x, with a Reset in the middle of a frame |
| [smrpg-disproof-runs](smrpg-disproof-runs/) | Separate runs that tried to break results: Mario alone, 015 alone, the Rose Town trade |

## save-reset
Notes: [SAVE_RESET_RESULT.md](save-reset/SAVE_RESET_RESULT.md)

| File | What it does, in its own words |
|---|---|
| [bowyer.py](save-reset/bowyer.py) | Early file from before Bowyer (party of 2) over a later file from after Bowyer: cuts after the party, before byte 45E ($706E) |
| [bowyer_fix.py](save-reset/bowyer_fix.py) | Smallest button-reachable change that makes a pre-Bowyer file match a post-Bowyer one (coins in both, consumables used up in the early one) |
| [build.py](save-reset/build.py) | Builds half-written test files from COPIES. Never point OUT at an emulator's save folder. |
| [keys55.py](save-reset/keys55.py) | offline, read-only: key item list and the 15 bytes after it in every preset save (slot 1) |

No description inside, mostly helpers (see the notes): `lib.py`, `run_pairs.py`.

## boot-test
| File | What it does, in its own words |
|---|---|
| [boot.py](boot-test/boot.py) | Boots half-written save files in memory only (libretro core; nothing is ever written to a .srm). |
| [d232.py](boot-test/d232.py) | mixed/D from its boot state. FORCED placement on known cells (as into232.py), flags untouched except the maze counter $7045.4 that 2433 needs. |
| [d_out.py](boot-test/d_out.py) | From L232 (mixed/D): buttons only to the far exit, then the world map, then Moleville. BFS over 16 px cells. |
| [exit232.py](boot-test/exit232.py) | Short: where is the far exit of L232, and does it work from mixed/D? FORCED placement next to it, then buttons. |
| [map.py](boot-test/map.py) | From L232 near the exit: buttons to the world map, then try directions and A. Then the same with $706E.4 cleared as control. |
| [swap.py](boot-test/swap.py) | From the booted mixed files: buttons only. Opens the swap screen, tests the endless cursor, does one out-of-range swap. |

No description inside, mostly helpers: `d232_state.py`.

## real-reset
Notes: [REAL_RESET_RESULT.md](real-reset/REAL_RESET_RESULT.md)

| File | What it does, in its own words |
|---|---|
| [boot.lua](real-reset/boot.lua) | reset, then only buttons: Start through the title, slot 1, into the field |
| [lr2.lua](real-reset/lr2.lua) | A on frame 4; combo (nothing else held) from frame k for len frames. Logs when the combo check and the copy run. |
| [need.py](real-reset/need.py) | need.py resaved.bin image : for each value of byte 3D4, which cuts in 3C8-452 pass (checksum = 16-bit sum) |
| [pairs3.py](real-reset/pairs3.py) | both files saved with free block-bob phase (3D4 anywhere in 45..BB), nothing else edited: widest runs of passing cuts per pair |

No description inside, mostly helpers (see the notes): `code.py`, `helpers.lua`.

## easier-setups
Notes: [EASIER_SETUPS_RESULT.md](easier-setups/EASIER_SETUPS_RESULT.md)

| File | What it does, in its own words |
|---|---|
| [chain.lua](easier-setups/chain.lua) | whole route from power-on. img = save card (slot1 late, slot2 early, slot3 spare late). No memory write after the first line. |
| [early.py](easier-setups/early.py) | early pairs with no post-Bowser file: what differs in each part of the file, and how far the sum is off |
| [inn.lua](easier-setups/inn.lua) | one night at the Moleville inn from the doorway spot (80,133), then back out of the room and in again |
| [joins.py](easier-setups/joins.py) | every join/leave command in all events, with the flag tests above it; who uses party capacity (cmd 37) and in-party tests |
| [mkimg.py](easier-setups/mkimg.py) | mkimg.py out late early : slot1=late, slot2=early, slot3=late (spare), slot4 empty; last-used slot = 2 |
| [p1.lua](easier-setups/p1.lua) | find which waits give which value, from the doorway approach (h states), old file and new file |
| [pair2.lua](easier-setups/pair2.lua) | Moleville inn pair: 016 (after Bowser joined) re-saved in slot 1, then 015 (before) saved over it with a reset. Buttons only after the card is loaded. |
| [pairs2.py](easier-setups/pairs2.py) | widest cut run when byte 3D4 of the early file (a field-frame counter) is free; nothing else edited |
| [r1.lua](easier-setups/r1.lua) | retry over a slot emptied by an early miss (008 over 044) |
| [run.sh](easier-setups/run.sh) | start/cmd file/stop (own EmuHawk only) |

No description inside, mostly helpers (see the notes): `flow.lua`, `helpers.lua`, `swap.lua`.

## two-resets-2026-12-25
Notes: [NOTES.md](two-resets-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [kt.sh](two-resets-2026-12-25/kt.sh) | kt.sh id w1 n1 w2 n2 : two resets from power-on on a fresh emulator |
| [one.py](two-resets-2026-12-25/one.py) | one reset: for every preset pair, how many cuts share one checksum offset (offset can be fixed by a trade; 3D4 = bob is left free) |
| [pre.py](two-resets-2026-12-25/pre.py) | pick a one-time trade for 016 so that 012's repair trades stay short |
| [rank.py](two-resets-2026-12-25/rank.py) | one reset, Swap with no Bowser in the party. Odds = window / 16.64 ms, times the chance that the height byte fits (64-frame cycle, 45-BB hex) |
| [t7.lua](two-resets-2026-12-25/t7.lua) | exact second window on the real erased slot with the traded file: scan from a save state |
| [trade.py](two-resets-2026-12-25/trade.py) | shop trades for save 015 in Moleville (shop list, prices from the JP ROM). eff = change of the byte sum |

No description inside, mostly helpers (see the notes): `pl.py`, `two.lua`.

## never-used-slot-2026-12-25
Notes: [NOTES.md](never-used-slot-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [factory.lua](never-used-slot-2026-12-25/factory.lua) | one run from power-on to Smithy's Factory: no save states, no memory writes. CARD, ROWS, W, N, TAG set before this file |
| [ffreal.py](never-used-slot-2026-12-25/ffreal.py) | real button-made saves (one per wait) cut short over an FF slot: which wait + cut passes, and near misses. usage: ffreal.py file |
| [fullrun.lua](never-used-slot-2026-12-25/fullrun.lua) | one run from power-on: no save states, no memory writes. CARD, ROWS, W, N, TAG set before this file |
| [pick.py](never-used-slot-2026-12-25/pick.py) | given real saves made after a shop trip, find the shopping list that passes over an FF slot. usage: pick.py waitsfile presetfile buyrows(done) maxops |
| [pick2.py](never-used-slot-2026-12-25/pick2.py) | given real saves made after a shop trip, find the shopping list that passes over an FF slot. usage: pick.py waitsfile presetfile buyrows(done) maxops |
| [repl.lua](never-used-slot-2026-12-25/repl.lua) | polls io/cmd.lua, runs it, writes io/out.txt ; only touches this folder |
| [run.sh](never-used-slot-2026-12-25/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |
| [run9.lua](never-used-slot-2026-12-25/run9.lua) | one run from power-on, Mario + Mallow: no save states, no memory writes. W, N, TAG, DOWN set before this file |
| [slots.py](never-used-slot-2026-12-25/slots.py) | what do the unused slots in ChessScholar's preset files and other .srm files hold? read only |
| [start.sh](never-used-slot-2026-12-25/start.sh) | start.sh card : close the test emulator, put the card file in its save folder, start again |
| [window.py](never-used-slot-2026-12-25/window.py) | how many reset positions can pass over an all-FF slot, for real saves. Works on collected wait files. |
| [window2.py](never-used-slot-2026-12-25/window2.py) | two-reset idea: first reset leaves a slot = new bytes up to B, FF after (sum may fail; the game only writes FF to byte 0). A second, wide reset then replaces bytes ... |

No description inside, mostly helpers (see the notes): `f1.lua`, `f3.lua`, `g1.lua`, `g3.lua`, `helpers.lua`, `m1.lua`, `m3.lua`.

## no-bowser-loop
Notes: [NOTES.md](no-bowser-loop/NOTES.md), [disproof-check/NOTES.md](no-bowser-loop/disproof-check/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [disproof-check/run4.sh](no-bowser-loop/disproof-check/run4.sh) | run4.sh jp/us n1,n2,... : fresh emulator, card from the file only, chain of laps |
| [run.sh](no-bowser-loop/run.sh) | start/cmd file/stop (own EmuHawk only, low priority) |

No description inside, mostly helpers (see the notes): `early.lua`, `helpers.lua`.

## reset-window-2026-12-25
Notes: [NOTES.md](reset-window-2026-12-25/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [f2.py](reset-window-2026-12-25/f2.py) | object-shown commands in all event scripts: room + object, to test against the room number table |
| [fl.py](reset-window-2026-12-25/fl.py) | who sets flags in $7052-$7062 : event -> list, to see what sits between 'before' and 'after Bowser' |
| [hd2.py](reset-window-2026-12-25/hd2.py) | window length if HDMA were heavier: 144 bytes x 52 clocks, line 1364, refresh 40 |
| [rt.py](reset-window-2026-12-25/rt.py) | object-shown table: build code C1:5BB8 and the reader C0:99xx |

No description inside, mostly helpers (see the notes): `m1.lua`, `m2.lua`.

## smrpg-save-lookup
| File | What it does, in its own words |
|---|---|
| [py/build_table.py](smrpg-save-lookup/py/build_table.py) | Every ordered pair of saves, every stopping point -> out/lookup.sqlite |
| [py/flags.py](smrpg-save-lookup/py/flags.py) | Story flag list from the JP 1.0 event scripts -> data/flags_raw.json. Everything here is read from the ROM. |
| [py/graph.py](smrpg-save-lookup/py/graph.py) | The whole game as one map: rooms, world map stops and script commands (JP 1.0) -> data/graph.pkl |
| [py/lib.py](smrpg-save-lookup/py/lib.py) | Shared parts. c = stopping point: the first c bytes are new, the rest is still the old save. |
| [py/mixreach.py](smrpg-save-lookup/py/mixreach.py) | Every mix of two presets: which places could it reach that NEITHER file could? -> out/mixreach.txt |
| [py/mkdata.py](smrpg-save-lookup/py/mkdata.py) | Item names, prices and shops from the calculator project, room names from Lazy Shell's list -> data/game.json |
| [py/mksaves.py](smrpg-save-lookup/py/mksaves.py) | Collects every known save into data/saves.json (55 presets + saves from the known setups). Reads only, never writes to a card. |
| [py/reach.py](smrpg-save-lookup/py/reach.py) | What can a file reach without any scripted fight? flags() -> rooms and world map stops |
| [py/swap.py](smrpg-save-lookup/py/swap.py) | Rank every pair that turns on Swap without Bowser (3 or fewer members), one Reset -> out/swap_pairs.csv |
| [py/swaptrades.py](smrpg-save-lookup/py/swaptrades.py) | Easiest trades for every 125 / 112+ point Swap pair -> out/swap_trades.txt |
| [py/trades.py](smrpg-save-lookup/py/trades.py) | Cheapest things a player can do to move a save's total. plans(save) -> {change of the total: (cost, steps, coins after)} |
| [py/verify.py](smrpg-save-lookup/py/verify.py) | Rebuild the best Swap pairs byte by byte: do the trade, use the same walk, then test every stopping point with the game's own total |

No description inside, mostly helpers: `py/why.py`.

## smrpg-calculator
Notes: [NOTES.md](smrpg-calculator/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/chart.py](smrpg-calculator/py/chart.py) | letter chart: total T (coins + EXP + Jumps/2 + 26 if LV 2, coins 256..511) -> third letter, code T-181 |
| [py/truth2.py](smrpg-calculator/py/truth2.py) | independent of the page: names read straight from the ROM, one table entry per id; totals of the front part from the raw save files |

No description inside, mostly helpers (see the notes): `py/build.py`, `py/dump.py`, `py/tr2.py`, `py/truth.py`, `src/core.js`, `trade/dbg3.py`, `trade/tr2.py`, `trade/tr3.py`, `trade/tr9.py`.

## smrpg-second-emulator
Notes: [NOTES.md](smrpg-second-emulator/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [py/final.py](smrpg-second-emulator/py/final.py) | One run from power-on in Snes9x: plain button list, one real Reset after N instructions of the frame after the A press. No save states, no memory edits. |

## smrpg-disproof-runs
| File | What it does, in its own words |
|---|---|
| [mario-alone-swap/mario.lua](smrpg-disproof-runs/mario-alone-swap/mario.lua) | KIND hit/full ; W wait ; N reset instr ; CARD ; SLOT2 'ff' or other (needs the overwrite question) |
| [mario-alone-swap/run1.sh](smrpg-disproof-runs/mario-alone-swap/run1.sh) | run1.sh TAG rom(jp/us) RI/nil WAIT [script] [srm] |
| [mario-alone-swap/two.lua](smrpg-disproof-runs/mario-alone-swap/two.lua) | two resets into the never-used slot 2: 1st from the untouched save (cut C1), then the shop trade, 2nd from the traded save. MODE scan/run |
| [pair.lua](smrpg-disproof-runs/pair.lua) | MODE: 'run' contiguous reset at RI ; 'scan' maps edges ; WO WN waits ; K1 K2 slot keys |
| [rose-town-shop-trade/mk3.py](smrpg-disproof-runs/rose-town-shop-trade/mk3.py) | save at the Rose Town inn 2F block at many waits. mk3.py KEY statefile |
| [rose-town-shop-trade/rt1.py](smrpg-disproof-runs/rose-town-shop-trade/rt1.py) | 012/015 from Moleville inn to Rose Town, buttons only; then list exits on the way to room 95 |
| [rose-town-shop-trade/rt6.py](smrpg-disproof-runs/rose-town-shop-trade/rt6.py) | shop -> town -> inn -> block, buttons only |
| [runlong.sh](smrpg-disproof-runs/runlong.sh) | run1.sh TAG rom(jp/us) RI/nil WAIT [script] [srm] |
| [swap-from-015-alone/back2.py](smrpg-disproof-runs/swap-from-015-alone/back2.py) | part B party (Bowser just joined) walks from Booster Tower back to the Moleville inn, buttons only. usage: back.py TAG |
| [swap-from-015-alone/inn2.py](smrpg-disproof-runs/swap-from-015-alone/inn2.py) | map spot -> Moleville inn -> save block, many bob waits. inn.py IN KEY |
| [swap-from-015-alone/town.py](smrpg-disproof-runs/swap-from-015-alone/town.py) | map/town -> item shop (look/trade) -> inn -> save. town.py IN KEY look/trade |

No description inside, mostly helpers: `lib.lua`, `mario-alone-swap/ffh.lua`.
