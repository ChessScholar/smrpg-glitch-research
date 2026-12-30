# How cutting a save works (JP 1.0)

Answers: what the game does during a save, what each save byte means, what a Reset at each point leaves, how to read the result.
Byte numbers are hex. Measured in BizHawk 2.11.1 (SubBSNESv115+) unless marked.

## The copy
- A slot is 0x800 bytes. The game builds the save at 7F:F800, then copies it over the slot front to back with one block move (MVN at C3:4C16, 52 clocks a byte, interrupts off). No "unfinished" mark.
- One byte takes about 2.58 microseconds. Byte 3C2 to byte 452 = 7,936 clocks = 0.3695 ms. The whole copy is about 5.2 ms: 26.8 to 32.0 ms after the game reads the final A, slot in use. Into an empty slot (no question asked) it comes 1.3 ms earlier.
- Reset during the copy: new bytes in front of the cut, the slot's old bytes behind it.

## The total ("checksum")
- Bytes 000-7FB added up, plus the 16-bit check value at 7FC-7FD, must equal FFFF (hex). The check value sits at the end, so a cut file keeps the OLD one: **the mix must have the same total as the old save.**
- If it doesn't fit, the boot writes FF into byte 0 only. File select shows an empty slot, all other bytes stay. The next save writes over them from the front (both tested, JP).
- A pair whose totals fit works in both directions with the same stopping points (arithmetic).
- Order in the bag doesn't matter. An empty bag place counts as 255, so picking up an item usually lowers the total.

## What is where
| Bytes | Meaning |
|---|---|
| 000-063 | Mario, Peach, Bowser, Geno, Mallow, 14h bytes each: level, HP, stats, EXP, gear, specials |
| 064-081, 082-09F, 0A0-0AE | gear, items, key items |
| 0AF-0B0, 0B1, 0B2, 0B3-0B4 | coins, FP, max FP, Frog Coins |
| 0B5-0BC | file name |
| 0BD/0BE, 0BF, 0C0, 0C1 | Jump uses, Mystery Egg / Lamb's Lure, Super Jump record, Lucky Jewel. No menu shows them |
| 0C8-0CC | leftovers of enemy magic and special attacks. 0C8 changed in 7 of 47 test fights, so a fight can spoil a planned total |
| 0CD/0CE | mine cart record |
| 0CF-3BF | FF in all 55 presets. This is what makes the wide windows wide |
| 3C0-3C1 | room, low byte then high byte |
| 3C2, 3C3-3C7 | party size, party places 1 to 5 |
| 3C8 | goes to $3176 |
| 3D0 / 3D2 / 3D4 | Mario's position. 3D4 = height of the save box when he hits it, 45 to BB, repeats every 64 frames |
| 3D8-3E7 | camera, set by how Mario walked to the box |
| 3F0-4EF | story flags $7000-$70FF (byte = 3F0 + low byte of the address) |
| 40A | differs between a save after a walk and one right after a load |
| 401-405 | leftover script bytes. They split the 015 over 016 window |
| 443 | $7053: bit 6 set by event 1331 with Bowser's join, bit 7 by event 1329 or 1364 |
| 452 | $7062, bit 2 = Swap |
| 466 | $7076, bit 0 = star flag. If on, save boxes refuse |
| 471 bit 6 | blocks Mallow's join (event 331) |
| 473 | blocks Geno's join (event 2448) |
| 4F0-69B | "object is here" bits. **59C** blocks Bowser's Tower scene (event 1331) |
| 69C-6DB | opened treasure boxes |
| 6DC-7FB | unused |
| 7FC-7FD | check value |

## What a cut at each place gives
| Cut | The hit is |
|---|---|
| 0B1 to 3C0 | new levels, bag, coins; old room, party, story. Repeats things, never skips. A dupe works here |
| between 3C0 and 3C1 | a room neither save was in. One stopping point, tools only. See `../early-warps/` |
| 3C3 to 452 | new party and room, old Swap flag. **This is the Swap case.** Best stretch 3C7 to 443 |
| 453 to 59C | new party and flags, Bowser's Tower scene not done yet: he joins again |

## What file select shows
| Slot | Meaning |
|---|---|
| old file, unchanged | too early |
| empty | cut inside the copy where the total doesn't fit |
| a mix | hit |
| whole new file | too late |
Over a never-used slot "too early" also shows as empty.

## Facts worth knowing
- The save uses the box's own spot, whatever side Mario jumps from.
- Preset bytes are not what a fresh save writes: four camera-like bytes, 40A and 497 change on a real save. Plan with saves made by the game.
- L+R+Start+Select can't cut a save (DEAD, see `ruled-out.md`). Only the console's Reset button.
- An emulator resets between two instructions, so it can't show whether a console damages the byte being written.
- In BizHawk: Reset on plus a **Reset Instruction number** on the same frame. The number belongs to one exact set of inputs. After any change before the save, find it again.
- FXPak firmware (code read, not tested): holding Reset about 1 second, or two presses within 0.23 s, writes the slots to the card and opens its menu.

