# Steps: Swap from preset 015 alone (JP 1.0)

Answers: the full step list, at the Moleville inn corner or at Mario's Pad (マリオの家).
Result of a hit: Mario, Mallow and Geno, no Bowser, いれかえ (Swap) in the X menu.
Label: REAL, TOOL-ONLY so far. 3 of 3 from power-on in BizHawk for each place, Resets aimed by script. No separate disproof run. Nobody has hit it by hand. US not tested, expected similar.

Slots on file select: 1 top left, 2 top right, 3 bottom left, 4 bottom right.
In the worked example below, **slot 2 = 823 coins (before Bowser), slots 1, 3 and 4 = 754 coins (after Bowser)**.

## A. The new save (once)
1. Load 015. Leave Moleville and cross Booster Pass. Fights are fine here.
2. Go back to the Moleville inn and save in **slot 2**. Write down your coins (823 if you didn't fight). Don't reset or load now; keep playing.

From here until the end of part B: **no fights, no damage, no items used, no sleeping, no pickups.**

## B. The old save (once)
"Old save" = the same game after Bowser joined and after the shop trade.
1. Go to Booster Tower on the map. Talk at the door and walk back, and Bowser joins. Leave and return to Moleville.
2. In the item shop:

| Step | Coins after |
|---|---|
| Start | **823** |
| Buy 1 **フィンガーショット** (Finger Shot), 2nd in the list, −50 | **773** |
| Buy 1 **メイプルシロップ** (Maple Syrup), 9th in the list, −30 | **743** |
| Sell **ばっちいパンツ** (Work Pants) under うる / そうびひん (Sell equipment, 3rd line), +11 | **754** |

3. You must have exactly **69 coins less** than you wrote down. This only works if you started with 768 to 836 coins.
4. Save at the inn in **slot 1**, then again in slots 3 and 4 as spares.

(The test run had one fight and went from 829 to 760. The 823 to 754 numbers come from the same trade, worked out from the prices and the checksum; 823/754 was tested with the coin number edited.)

## C1. Corner re-save at the Moleville inn (once, slot 2 first, then slot 1)
This lifts the window from 0.04 ms to 0.32 ms.
1. Load the file, walk out of the inn room and come back in.
2. Tap Up very briefly. Hold Left until Mario stops, then hold Up until he stops. Do Left and Up once more. He should be in the corner next to the save block. [Picture](../../images/corner_guide.png).
3. Keep holding Up. The block floats up and down. Press B just as it starts to come down from its top.
4. Save on the same slot. When it asks, press Up to はい (Yes, the upper choice), then A. Press Reset.

Then the copies: load slot 1 and hold Up the whole time, don't walk. Press B about 0.1 s after Mario's feet touch the floor. Save on slot 1 and press Reset. The same again for slot 3, then slot 4, loading slot 1 each time.

## C2. Or Mario's Pad instead of the corner (once, no fights)
The camera fixes itself there, so there is no corner walk. Same odds. Corner saves that sit in the same place in every slot are just as good.
1. Load slot 2 (823 coins). Leave the inn and Moleville, follow the [map picture](../../images/pad_map.png) to Mario's Pad.
2. Follow the [block picture](../../images/pad_block.png): get Mario to the left of the block until the trees stop him, come back in front and leave a gap. Jump, save on slot 2, then Reset.
3. Load slot 1 (754 coins) and do the same, but save on **slot 3**. Then Reset.
4. After that, never save over slots 2 and 3. One badly timed jump there would ruin them without any sign.

Map from Moleville to Mario's Pad: Right, A, Right, Right, Up, Right, Up, Up, A, Up, Left, A.

## D. One try
Mario's Pad only, first: load slot 3, hold Up, press B about 0.1 s after Mario lands, save on slot 1, Reset.
1. Load slot 2 and do that same jump (hold Up, B about 0.1 s after landing).
2. Press Left to slot 1, then A, then Up to はい (Yes, the upper choice).
3. Press A, then Reset about 37 ms later. Any gap from 30 to 45 ms is about equally good.
4. If slot 1 isn't empty, load it and press X. いれかえ (Swap) is the last line of the top right box, under ちず (Map).

| Coins | いれかえ | Result | Next |
|---|---|---|---|
| 823 | there | **Hit** | Save it on slot 4 |
| 754 | there | Too early | Nothing is damaged. Try again |
| 823 | missing | Too late | Put slot 1 back |
| slot is empty | | Close miss | Put slot 1 back |

Put slot 1 back: load slot 3, same jump, save on slot 1, Reset.
File select can't tell a hit from a too late with these saves. That stays so: the place always says Moleville, and a different star count would cost more than half of the window.

## Camera check
| Step | What the camera should do |
|---|---|
| Corner re-save | Scrolls while Mario walks, then stops. At the jump the picture slips about 3 pixels, which is normal |
| Copies and every try at the inn | **No movement at all** from the end of the fade-in until the save menu opens |
| Tries at Mario's Pad | May slide a little during the jump. That's fine |
- If it moves in a copy or a try, Mario probably walked (Left or Down pressed with Up). Don't save. Reset and load again. If already saved, redo the corner steps for that slot.
- Quick check: load slots 1 to 4 one after another. The room should sit in exactly the same place in all of them.

## Faster loop after a too late (823 coins, no Swap), tested in the emulator
Slot 1 now holds the same save as slot 2, so no Reset is needed yet.
1. Close the menu with B and hold Up.
2. Press B just as the block starts to come down from its top.
3. Do the next try on slot 3 instead of slot 1, then look at slot 3 afterwards.
Always keep one good 754 save. When only one is left, load it and copy it back to the other slots.

## Facts behind it
- 125 cuts, 3C7-443. Reset at instruction 10081-10205 of the 2nd frame after A in the test runs, 29.26-29.58 ms after the game reads A.
- Without matching jump height and camera only cuts 3C7-3D4 work: 14 cuts, about 34 us. 3 of 3 with real Resets (waits and instruction 2/7/10090, 4/11/10077, 6/0/10093). Full window at 5/3/9 with 10083/10143/10195, 3 of 3.
- The corner routine gave the same camera in 17 of 17 walks. Simpler walking in the inn gave it only about half the time. At Mario's Pad 28 of 28 had the same camera, and all 277 pairs with matching heights had the full window.
- Three extra ways to stand in the same spot by hand failed: corner push without the routine, full jump first, reload and step.
- Don't raise a level to see misses on file select: about 9 fights and a new trade, and hidden save byte C8 changes in some fights (3F to 03, FORCED test), which would ruin every hit without a sign. What writes C8 is open.
- An extra camera save was tried and removed, because a badly timed jump could spoil a slot unseen.
- The first part-C list (any jump, no corner, 1 in 490 or 1 in 330) was replaced by C1 25 minutes later.
- Both saves of the first runs were made in Snes9x and moved to BizHawk for the Resets. The later 3 of 3 runs were from power-on in BizHawk.
- Working folders: `save-reset-2026-12-24/corner-routine-015-alone`, `smrpg-disproof-runs/swap-from-015-alone`.

