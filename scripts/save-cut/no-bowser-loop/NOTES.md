# Save reset without Bowser: earn the same rewards again (Dec 25 2026)

STATUS: the shop basement loop is tested. Results first, the earlier planning notes are below.

## Result: Mushroom Kingdom flower loop
Emulator BizHawk SubBSNES, private copy, 1 instance. Start card: the preset 001 in slot 1, bytes unchanged. Script `early.lua`, function full(n, wait).
- The basement box at (480,336) is hidden: the first jump shows it, the second gives max FP +1. Current FP doesn't change. Box bit: $3D81.2 (file byte 69D).
- Shop prices: Mushroom 4 (sells 2), Honey Syrup 10, Pick Me Up 5, Able Juice 4. Buying 1 Pick Me Up and 2 Mushrooms, then selling 3 Mushrooms, changes the byte sum by -1. The flower adds 1. Total 0.
- New save made at Mario's Pad (slot 2), so file select shows a different place from slot 1.
- Working cuts: 782 in a row on both ROMs (bytes B3-3C0), calculated 1.95 ms. JP instructions 9292-10073 of the 2nd frame after A, US 8956-9737.
- Misses, by distance from the window: up to 0.45 ms early = empty, earlier = old file untouched. Up to 2.7 ms late = empty, later = whole new file.
- The jump onto the save block had 0, 7 or 13 extra frames of waiting before it. It made no difference.
- The second box (576,336,z5) was not reached from the floor or the bottom of the stairs. Higher steps were not tried.

| ROM | Runs from power-on, no save states | Max FP |
|---|---|---|
| JP 1.0 | 3 of 3, reset at instruction 9400, 9700, 9990 | 11, 12 after the reset, 13 after the second flower, save and power-on |
| US | 3 of 3, reset at instruction 9050, 9350, 9650 | same: 11, 12, 13 |

Not tested: a person, a console, a third lap, a separate check.

## Same block, just before and after the box
Saves compared at the inn block, same walk, equal 3D4. Opening the box also changes 41C ($702C), 44E ($705E.6), 497 ($70A7), 4B8 ($70C8, the box counter), besides 69D and 6B2.
So equal sums can hold from B3 to 41C only: 874 cuts, 2.2 ms. The hoped-for 3.7 ms does not work with this box. Measured on JP: exactly 874 resets in a row passed (old file written into the slot by the script for this measurement).
It would also hide a hit on file select and make the jump timing matter for the last 72 cuts. Not worth it over the Mario's Pad version.

## What comes back
A cut anywhere from byte CF to 3C0 keeps bytes 0-CE new (stats, EXP, HP, gear, items, coins, FP, Frog Coins) and everything after it old.
- Story flags 3F0-4EF: old side. Scenes, bosses and gifts come back.
- Object "taken" bits 4F0-69B ($2D20): old side.
- Box "taken" bits 69C-6BB ($3D80): old side. So boxes refill as well.
The two saves need equal byte sums over 0-CE. They don't need the same room.

## Best pair: Mushroom Kingdom inn, before Croco (save 001, L49)
- Route: inn L49 > town L23 > item shop L47 > basement L53. Boxes at cells (15,42,z3) event 3832 and (18,42,z5) event 3833.
- Both events use box type 0x20. Event 3072 turns that type into max FP +1 (command FD 57 with 1). Permanent stat gain.
- Save 001 and every later preset save still has both boxes untouched.
- Each flower should add 2 to the byte sum (current and max FP). The item shop on the way can take it back off: buying and selling an item loses a few coins.

## Coin totals
The file stores coins in two bytes and adds them, so totals 255 apart count the same. Any target has up to 4 matching totals below 1000 (example: 17, 272, 527, 782).
Changes to the sum: 1 coin = 1 (see the 255 rule), 1 Frog Coin = 1, 1 HP or FP = 1, losing an item = 255 - its id, gaining one = minus that.

## Other early pairs, ranked by use
| Pair | What you could earn again | Problem |
|---|---|---|
| Mushroom Kingdom inn, shop basement | 2 x max FP +1 | none found yet |
| Mario's Pad to after Mushroom Way (000/001) | Hammer, EXP, 2 boxes. Flower Jar too, source not traced | sum is 358 off, longer loop with a boss |
| Before/after Croco 1 (002/003) | Flower Tab, boss EXP, boxes | sum 523 off, long |
| Forest Maze area 9 (L227) | Red Essence box in the save block's own room | needs a save there with the box closed; no preset has one |

## Next
Boot `img/001only.bin` in the private emulator (`smrpg-hunt-realreset`, `early.lua`), walk the route, hit the boxes, fix the sum in the shop, save to slot 2, load it, save over slot 1 with the reset.
Leaving the inn: go left to about (96,700), then to the door at (64,752). Walking straight down gets stuck on the innkeeper.

## A hit must be easy to recognise
JP file select code (C3:4AA5-4B20 and 4B6E) reads, per slot: byte 0 (0xFF = empty, else Mario's level), name B5-BC, stars 4C5 ($70D5), place 4CF ($70DF, inferred from the preset saves).
Name and level come from the NEW save, stars and place from the OLD one. So make the two saves differ in level AND in place or stars. A hit then shows a mix neither save has.
- 015 over 012: old LV4 2 stars, finished save LV5 3 stars, hit LV5 2 stars. Not yet seen on screen.
- Seen on the US file select (`flower_us.png`): after a hit, slot 1 says Mushroom Kingdom and slot 2 Mario's Pad, and max FP is 12.
- Swap pair 015 over 016: all three look alike. Load and press X: 3 members + Swap = hit, 4 members = too early, 3 without Swap = too late. Visible pairs with preset saves have at most 27 cuts (011 over 016), before fixing the sum.
- Plan for the shop basement loop: old save at the Mushroom Kingdom inn at LV1 (never overwrite one spare copy). Reach LV2, hit both boxes, fix the sum in the shop, make the new save at the Bandit's Way block (L76). Hit = LV2 + Mushroom Kingdom, too late = LV2 + Bandit's Way, too early = LV1 + Mushroom Kingdom.
  Later laps stay readable because the spare copy stays LV1.
