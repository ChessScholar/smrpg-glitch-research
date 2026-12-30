# SMRPG static target list (step 3)

Built 2026-12-04 from the US ROM (SHA-1 1443115d…) and Lazy Shell's decompiled source. `jp\` has the same event tables for the bot's `SMRPG_J_bot.sfc`.

The two ROMs have identical level data, solidity tiles, solidity maps, exits, event fields and NPC tables. 369 of the 4096 event scripts differ, so only ROM offsets change between the two sets. The clip targets and warp selectors come out identical.

Everything here is **static**: a list of places to point the emulator search at. Nothing in it is a confirmed glitch until the bot reproduces it.

## Corrections to older notes

* **Solidity map:** WRAM **0x1B000 ($7F:B000)**, not 0x1B200. It is **not** 64-byte rows. It is Lazy Shell's layout: 4193 u16 tile ids, rows alternating 33 cells (even orth y) and 32 cells (odd y).
  * Cell index = `65*(y//2) + (33 if y odd) + x`
  * Cell centre in Mario pixels = `(x*32 + 16*(y%2), y*8)`. This matches `tile2px` in core.lua.
  * The closed-door dump matches the ROM decode on all 8386 bytes. The door cells are WRAM 0x1BACA and 0x1BB0C, which are orth (16,42) and (16,43).
* **Tile properties:** 1024 tiles × 6 bytes at ROM 0x3DC000.
  * Full wall = solid bit (b0.7) with no overhead slab, e.g. 0x00FF.
  * Tile 0x0000 is plain floor, not void.
  * Overhead slab = ceiling at ohz×16. This explains the 22 px jump cap in the password doorway.
* **Solidity mods** live at pointer table 0x1D8DB0, bank 0x1D.
  * Each mod record: x, y, w×h, then tiles packed as 1 high-bits byte per 4 low bytes.
  * Cells advance +33 per column (SE) and +32 per row (SW).
  * Level 177 mod #0 writes 0x0160 over the two 0x00FF door cells. So the mod *opens* the door, and the base map has it closed.

## Files

| File | What it is |
|---|---|
| `clip_targets.csv` / `.lua` | 256 ranked movement targets (see kinds below). The `.lua` version carries cells and pixel centres for Go-Explore biasing. |
| `wrongwarp_candidates.csv` | 199 rows: warp events whose destination depends on a variable or flag the event does not set itself. Lists writers, untested values and foreign writers. |
| `stale_read_candidates.csv` | 744 rows: conditional reads of shared/scratch memory that the reading event and its room's entrance event never initialise, where the branch changes warps, mods, battles, items or flags. |
| `entrance_skip_candidates.csv` | 140 warps (opcode 68 with the run-entrance bit clear) into levels whose entrance event does something: mods, NPC presence, flags. |
| `entrance_mod_levels.csv` | The 27 levels whose entrance event applies solidity mods, with every way in. |
| `warps.csv` | All 565 event warps: source event, destination level and coordinates, entrance flag, home levels. |
| `level_regions.json` | Per level: entrances, reachable cell count, unreached regions and what is in them. |
| `region_maps.txt` | Per level, 4193 chars: `.` reachable, `u` enclosed but unreached, `v` outside, `#` wall. |
| `oracle.lua` | Room-independent position oracle on the live WRAM map. See below. |
| `tools\` | The Python that produced all of this, the decompressed solidity maps, opcode tables and names. |

### `clip_targets.csv` kinds

* **gate (91):** a solidity mod opens a wall; the row lists what sits behind it.
* **trigger chokepoint (106):** an event field you must cross to reach exits or fields, with its top height vs. a 45 px jump. This is the Mack Skip class.
* **thin wall / ledge / low ceiling / solid edge:** barriers between the reachable region and an unreached region that holds exits, fields or chests.

## Using it in the bot

```lua
dofile(ROOT .. "analysis\\oracle.lua")
local why, info = oracle_check()        -- call only while controllable()
if why then LOG("ORACLE", oracle_str(why, info)) end
local T = dofile(ROOT .. "analysis\\clip_targets.lua")   -- T[k].level, .cells, .px, .kind, .needs
```

`oracle_check` returns one of:

* `"wall"`: ground point inside a full-wall tile of the **live** map, so doors closed by mods count.
* `"below_floor"`: z more than 6 px under the tile floor.
* `"static_u"`: standing in a region the static model says no entrance reaches. This is a soft signal.

Tested in Lua 5.4 against RAM dumps and dt2 data: all 34,217 dt2 positions from the password-door search return ok, and a point inside the closed door returns `wall`.

For a target, seed Go-Explore cells near `T[k].px` and use the oracle plus a flag diff as the hit test. That replaces fitting a wall line per door.

## Strongest leads (verify in this order)

1. **Does the engine clear $7043/$7044 on room load?** Set $7043.1 in RAM, change rooms, read it back. If it gets cleared, drop every `$7043.x`/`$7044.x` row in `stale_read_candidates.csv`. Most of the top stale rows depend on it, including Star Hill 2799, Marrymore Chapel 3809/673, Booster Tower 1331 and Moleville 1622/1648.
2. **Warp selectors on values set elsewhere:**
   * 1895, Factory trampoline: `$7026` is tested for 2/3/4/5; anything else lands at L475 (22,116,10). 57 scripts write $7026, with values 0, 1, 8, 12, 20, 21, 22, 26 and 35 plus inc/dec/copy.
   * 2360, Factory lugnut fall: destination picked by `$70C0` and `$7045.0-4`.
   * 2410-2416 and 2433/2435, Forest Maze underground: `$70AC` (1-6, else) plus `$7045/$7046` bits.
   * 3388, Sunken Ship Johnny's room: `$70AD`.
   * 621/622, Marrymore Inn: `$704C.1`. Several warps into these rooms skip the entrance event.
3. **Trigger chokepoints a plain jump clears:**
   * L332, castle entrance during Mack: field ev381, which runs battle pack 11. It sits only 8 px above the floor and gates exit→L328.
   * L95, Rose Town inn 2F during Bowyer: ev263 gates exit→L85.
   * Nimbus Land L61/L416/L438: house-door fields ev3618-3622 gate exits →L341-345. Their tops are 8 px above the 32 px floor.
   * L57, Kero Sewers: ev3315 gates exit→L58.
   * Pipe Vault L125/L129.
   * The Mack throne trigger (L326, ev373) also appears, as a 'too tall' chokepoint with NPCs next to it. That fits Mack Skip (walk on the Shysters) being a known instance of this class.
4. **Gates (doors opened by events):**
   * Booster Tower entrance L202 → exits to L43.
   * Booster's curtain room L192.
   * Marrymore outside L5/L64 → chapel L152.
   * Marrymore Inn 3F L11 → suite L12.
   * Nimbus Castle L118 → L409 and L412 → L413.
   * Seaside L304 → L314.
   * Rose Town L84 → L417.
   * Casino door L104 → L92.
   * Moleville Mines bombed walls L272/L281/L283.
   * Password door L177. An earlier 15-minute search covered this one.
5. **Ledges one boost away (48 px):**
   * Bandit's Way L207 → fields ev1715. This is where the known K9 jump is.
   * Land's End flowers L141 → exit L142.
   * Booster Tower L35 and L199.
   * Sunken Ship L175 → chests.
6. **Entrance skips:** Bowser's Keep 6-door room L454. Its entrance event 3376 *closes* doors with mods #0-5, and warps 3351/3376 enter L454 without running it.

## Validation done

* All 4096 event and 1024 action scripts parse exactly to their boundaries using Lazy Shell's length rules.
* 5952 in-script jump targets plus 798 cross-script jumps land on command boundaries; 2 don't.
* Decompression runs the `Lunar Compress.dll` (format 3) inside an x86 emulator. Level 177 matches the WRAM dump on all 8386 bytes, and the door mod reproduces the open/closed diff exactly.
* The reachability model puts **all 55** checkpoint positions (2019 practice saves) and 99.2% of the 34,217 dt2 positions in the reachable region. The rest are wall-edge rounding and mid-air points over the 64 px block.
* Known facts the search found again: 1895/$7026, Kero→Land's End tunnel events 3125/1582/1589/1674, entrance event 3224 reapplying the door mod.

## Known limits (where false positives come from)

* **Not modelled:** moving platforms, warp springs and NPC/enemy carries that move Mario by action script. Many 'ledge' and 'unreached' rows (Booster Tower platforms, Land's End flowers) are reached that way legitimately. Since v2 the bounce trampolines (event 1537: L141, L204, L207) are modelled as a 96 px lift within 4 cells.
* **Single floor per cell:** overhead bridges and second floors are ignored. Since v2, partial-quadrant solid tiles (141 of the 145 solid tile types; 6,476 cells in 284 levels) count as passable instead of as full walls; `oracle.lua` checks the quadrant Mario is in.
* **Assumed numbers:** Mario's height (10 px), jump climb (40 px) and field heights (h×16 px) are calibrated on level 177 only.
* **Approximate home areas:** an event's home area comes from entrance/field/NPC references plus the call graph. Events run from menus or the world map have no home and are scored lower.

## Test run 2026-12-04 (see TEST_RUN_2026-12-04.md)

Scratch-bit test, 13 Go-Explore targets (13 workers x 600 s), Forest Maze selector test. No exploit found. The run exposed two model errors (partial-quadrant tiles, trampolines); `regions.py`, `oracle.lua`, `clip_targets.*`, `region_maps.txt` and `level_regions.json` are the corrected v2.

## Re-running

```
python -I tools\analyze_events.py <rom.smc> tools\names.json tools <outdir>
python -I tools\regions.py        <rom.smc> tools\names.json tools <outdir>
```

The scripts need Python 3.8+ and nothing outside the standard library. `tools\solidity_maps.bin` is the decompressed cache. Only `lunar_emu.py`, which needs `pefile` and `unicorn` plus `Lunar Compress.dll`, can rebuild it.
