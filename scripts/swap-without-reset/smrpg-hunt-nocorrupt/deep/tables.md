# tables: lists built when a room loads or a script runs, with no upper limit (JP 1.0, code reading only)

## Ideas written down before looking (ways this could break)
1. Room object placement (index 7 up) with clones: more than 28 objects would run past 40:2D20.
2. Sprite graphics list: each new sprite id gets a slot in a table, no cap, writes past it.
3. OAM / sprite sort list: more than 128 sprite tiles or more than N objects in the draw order list spill past the buffer in BW-RAM 40:3A00 up, or in I-RAM.
4. Touch list built each frame (who touches whom): two bytes per pair, a crowd of enemies fills it and it runs into the next list.
5. Solidity and tile mods near a map edge: write lands before or after the map (7F:B000), or the VRAM update queue gets too many entries in one frame.
6. Effects list in 7F (shadows, weather, light beams): built at room load, no end check.
7. Silly: the text box. Long item name or number put in the message at run time makes the line longer than the buffer.
8. Silly: coin, flower, star popups. Hit many blocks at once and the popup list grows.
9. Silly: sound queue. Mash something that makes noise during a slow frame so the queue is not drained.
10. The palette animation list and palette set slots: room script adds one per call.
11. The code that the game copies into WRAM (7F:F760-F7F4) and into I-RAM ($0460) sits right behind data tables. Which table ends just before it?
12. Exit and field triggers: are they copied into RAM, and with what count?

## Tool
- tables_trace.py: clean code map from the real entry points only (S-CPU 0088, IRQ 0283 and 02A2, SA-1 8002, service calls 0000 and 0002). 53,833 instructions in C0, C4, C9, DD, no bad opcode reached, all jump tables bounded by hand.
- tables_stores.py: all indexed and pointer stores in that map. Bank C1 is not called by field code at all (only from C2, battle).

## Closed so far (addresses are JP, code read)
- Trigger list: 7F:F400 + 6 per cell, count $0240 (8 bit), filled at C9:6CBC and C9:6DFA with no cap. Next is code at 7F:F760 (144 cells). Most cells: room 41 = 46, then 222 = 42, 157 = 41. Static data, closed.
- Tile graphics animation list: WRAM $0100 + 14*n, count $03EA, room for 6 before the palette list at $0158. Room load (C0:218E) never goes over 6; rooms 61 65 154 416 429 430 438 506 are exactly full. The command that adds one (88 -> C0:4CB1, no cap) is used by no script.
- Palette animation list: WRAM $0158 + 16*n, count $03ED, room for 8 before the special entry $01D8. Command 89 (C0:4CDC) has no cap. Most: 1 from the room + 7 from a script = exactly 8 (rooms 54, 69, 496). A fade removes itself after its period (C0:266C); the 7-row fades last 32 frames (C0:2398) and every second batch comes after a longer wait plus text (events 331, 3480, 3499, 3508, 3658). Closed.
- FD 88-8B (pause, resume, remove, finish; C0:4D12) do not check the entry exists. 8A and 8B are used by no script. 88/89 only set or clear a bit, always on an entry that exists, except events 2292 in rooms 496 and 505 (ending) which touch $0100 with an empty list: no effect. Closed.
- Tile mod flags 40:3DA0: 106 saved mods of 128. Solidity mod flags 40:3DB0: 56 of 128. Object bits 40:2D20: 3135 of 3424. Box bits 40:3D80: 185 of 256. Command handlers check the mod number against the room's own range (C9:572A, C9:57AC). Closed.
- Tile mod queues: only mods of the current room are drawn (C9:575F). Largest is 2912 bytes (room 449), largest in one go under 3 KB, buffer 7E:A000 has 24 KB. Skipping every other frame ($0248, C0:31C8) at most doubles it. Closed.
- Sprite record list: I-RAM $3490 + 12 per sprite kind, count $3102, no cap (C0:9C4A). 52 fit before $3700, the SA-1 stack page ($37FF down). Room load needs at most 36 (room 64), 34-35 in rooms 29 107 440 496 509. Popups can add a kind each (C0:933B, 48 popup types, sprites C0-F3) but a room would need 17 different new popup kinds. Closed on count.
- Sprite tile slots: bit field I-RAM $31B2, 48 bits, search length $31D7 (C0:9547). Room data asks for at most 36. Closed.
- Sprite palette list: $31F0 + 2*n, count $31D0, no cap (C0:9D9B). Above it is scratch $3200. Not under any target. Closed.
- Overlay pieces: $3210 + 10*n (C9:4B47), most 23 (room 168), 24 fit. Kinds at $3200: most 12 of 16. Closed, exact data.
- Trace effect DD:A185 (save-file style melt) works on fixed buffers 40:58E0, 40:6238. Closed.
- Touch grid 40:3DF0 / 3E70 (C9:7C35, C9:BC04): fixed 9-wide work grid, index starts at $2D and moves by constants. Closed.
- Draw list: tile records 40:3660 + 5 per tile (C0:6CCC, no cap, 186 fit before 40:3A00), group arrays 40:3A00, 3A80, 3B00, 3B80, 3C00, 3C80 + 2 per group (C0:6BE2, no cap, 64 fit). They only grow UP, away from 40:3000-30FF. Going up they would meet the taken bits at 40:3D80 only at 128 groups or 364 tiles.
- Text: runtime words go to 7E:2D00 (max 256 bytes, C0:6032), text line copy 7F:7C00 with an 8-bit index (C0:63B3), tile map 7E:2A04 with an 8-bit index (C0:5C7C), nothing reaches 7E:3000. A name or item word that is empty would send the text pointer to bank E2-E4:2D01 (C0:6095, C0:5F46), only cosmetic; file name is used by one message (2800, events 1368/1369) that ends right after it. No item has an empty name. Closed.
- Sound: one mailbox at WRAM $1D00 with a busy flag $317F (C0:F4F0), no queue. Closed.
- Palettes, tile rows, HDMA tables in 7F:7E00: fixed sizes. Closed.
- Tile and solidity mods: every room is 64x64, every mod ends inside its map (tables_edges.py). Closed.
- Hit block code C9:5815 (found new): $315A/$315C from C9:B8D5. Adds 1 or 2 to 4 rows of tile numbers and rewrites 5 solidity cells. Solidity index is checked (C9:5AE6 CPX #2122). The tile index is not, row is 8 bit so it stays under 7F:8300. Not a target.
- IDEA NEW: BW-RAM is 32 KB (header 7FD8 = 05), so a write past 40:7FFF lands on 40:0000 (save slots), 40:2000 objects, 40:3000 flags. The sprite picture writer (C0:A2F5 up, C0:A530) starts at 40:4000 + slot*40h and has no end check. Check the highest slot per room.
- Sprite picture slots, answer: highest first slot in any room is 54 (40:5500), end slot 60, no room wraps (tables_slots.py). Slot number is 8 bit, so the start is never above 40:7FC0. Closed; the wrap to 40:0000 is not reached.
- CORRECTION to the draw list line above: the sort index list is a separate list at 40:3D00 + 2 per group (C0:6E31, no cap). It meets the taken bits 40:3D80 at group 65, not 128. A static count (2 groups per object plus overlay pieces, everything on screen and in the air at once) gives at most 56 (room 154), then 52 (496), 51 (157), 50 (79, 261). Popups are not in that count. Grows up, so never 40:3062. Closed for Swap.
- NEW IDEA, checked: the tile count of a draw group shares its byte with the layer bits (C0:6CDA INC on 40:3C81+2g, C0:6DAA AND #3F). 64 tiles in one group would read as 0, and C0:6DBB is do-while with a 16 bit counter (C0:6E1C DEC $78), so it would write 65536 tiles upward from 40:3440 and wrap. Biggest picture in the game has 32 tiles (sprite 511 room 351; tables_molds.py, all 1024 sprites). Empty groups are reused or dropped (C0:6BF9, C0:6D6B). Closed on data.
- Tile records: 186 fit before 40:3A00, 313 before the count bytes 40:3C81. Most tiles if a whole room were on screen: 188 (room 251). OAM output past 128 tiles only garbles the picture. Closed.
- Result: no lead survived. Not done: live popup counts per room, unpack target sizes (C0:F7AC has no end check, static data), C2/C3 lists.
