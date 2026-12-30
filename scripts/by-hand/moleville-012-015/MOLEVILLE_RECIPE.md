# Moleville: 015 over 012, with the Reset button

**What you get:** the 015 party, items and coins (Mario LV 5, Geno LV 7, Mallow LV 5, 804 coins) in the 012 story, with the last part of the mines still to do.
**What you don't get:** the Swap menu. Neither file has it. See the last section.
**Tested:** JP 1.0 and US, 3 of 3 each from power-on, emulator only (BizHawk, SubBSNES core), buttons plus one timed Reset. No edited memory.

## What you need
- `MOLEVILLE_12_15_READY.srm`: the shop trade is already done. The trade was made with buttons on JP 1.0 and the file works on both versions.
- Or `MOLEVILLE_12_15_BEFORE_SHOP.srm`: your presets 012 and 015, bytes unchanged. Do the shop part yourself.

Back up your own save first. Rename the file to match your ROM's name. If your emulators share one save file, use a copy of the ROM with a different name, so this never touches the shared one.

| Slot | What is in it | On file select |
|---|---|---|
| 1 | 012, the target | LV 4, 2 stars |
| 2 | 015, the save you load | LV 5, 3 stars |
| 3 | spare 012, never save over it | LV 4, 2 stars |
| 4 | empty, for keeping your hit | |

## Shop part (skip it with the READY file)
1. Load slot 2. You are at the inn with 823 coins.
2. Leave the inn and go to the item shop, the next house to the left.
3. Buy 1 Maple Syrup (30 coins, last on the list).
4. Sell equipment: sell 1 Work Pants (11 coins).
5. Check that you have **804 coins**. Don't sleep, fight, or buy or use anything else.
6. Go back to the inn block and save in slot 2.

Why: the game adds up the file's bytes and erases a file that doesn't match. Plain 015 is 38 too low at every working spot, so no Reset moment can work. This trade adds exactly 38.

## The Reset
1. Load slot 2. You stand right next to the save block. Hold Up and press B (B alone misses it).
2. Pick slot 1. It asks if you want to overwrite. Move to Yes.
3. Press A, then Reset almost at once, like two fingers rolling.
4. Look at slot 1 on file select.

How and when you jump on the block doesn't matter here.

## What slot 1 tells you, from earliest to latest
| Slot 1 | Cursor | Meaning | Do this |
|---|---|---|---|
| LV 4, 2 stars | still on slot 2 | Reset came before the save started | Try again, later |
| LV 4, 2 stars | on slot 1 | Too early, by up to about 2 frames. Nothing is damaged | Try again, a touch later |
| Erased | on slot 1 | Off by less than 3 thousandths of a second | Put 012 back, try again |
| **LV 5, 2 stars** | on slot 1 | **Hit** | Load it, save in slot 4 |
| LV 5, 3 stars | on slot 1 | Too late | Put 012 back, press sooner |

**Put 012 back:** load slot 3, jump on the block, save over slot 1. Then load slot 2 and try again.
An erased slot can come from just before or just after the good moment. If it was just before, trying again without putting 012 back also works, but you can't tell which one it was.

## Odds (calculated, not tried by a person)
- The good moment is 769 bytes long, about 1.9 ms.
- About 1 in 15 to 50 tries with normal human timing.
- Of the resets that land inside the save (the ones that erased slot 1 with plain 015), about 1 in 3 is a hit with the traded file.

## The version that opens the Swap menu: 015 over 016
- Slot 1 has to be 016, a save from **after Bowser joined**. So this is not a way to get Swap without Bowser.
- Do NOT do the shop trade. Use plain 015 with 823 coins.
- 1. Load 016, leave the inn, come back in, stand under the block, jump and save over slot 1.
- 2. Power off and on, load 015, do the same walk, jump, pick slot 1, Yes, A, Reset.
- 3. The good moment is only 57 bytes, 0.14 ms. The block's bobbing height at your jump also counts, and it has to be exactly right compared with the first save. The block bobs once every 64 frames, and only about 2 of those frames fit.
- 4. By chance that is roughly 1 in 6,000 or worse (calculated). The earlier "1 in 200 to 700" assumed the right jump frame. This one is TOOL-ONLY.
- It worked 3 of 3 on JP 1.0 and US with exact inputs, and a separate check repeated it. JP: wait 8 frames before the first jump and 27 before the second, reset at instruction 10148 to 10204 of the 2nd frame after A. US: 8 and 29, 9832 to 9888. The full input list is in `easier-setups/EASIER_SETUPS_RESULT.md`.
- How to see a hit: the file loads with Mario, Mallow and Geno, and Swap is in the X menu. You don't need the long Down scroll to know.
- After it: a fake party member can take Mario from LV 5 to 15 in one fight (`FAKE_MEMBER_RESULT.md`). That was run from a rebuilt file, and a full run with the real Reset is still pending.

## On a real console
Dec 25 2026: ChessScholar, by hand on a console, with the plain 015 file (which can't pass). Slot 1 came out unchanged, unchanged with the cursor on slot 1, or erased. The erased slot shows that a hand-pressed Reset can stop the save partway on real hardware. No hit yet. The ROM version and whether it ran from an sd2snes were not stated.

## Not tested
A hit on a console or by hand, and playing the mines after a hit. The Bambino Bomb is missing from the bag after a hit. The script for the bombable wall only checks story flags, not the bag, so it should still work.

## Selling everything instead (calculated, not run)
No gear, no items and 999 coins in both files doesn't match: 015 is 38 too high (stats +224, missing Bambino Bomb +120, bytes CD-CE -306). With 999 coins in 012, 015 needs 961, 706, 451 or 196. The window stays 769 bytes. From 999, buying and selling back 2 Mid Mushrooms and 1 Punch Glove gives 961.

## Played through as written (Dec 25 2026, emulator, buttons only, no save states)
Start: untouched 012 in slot 1 and 015 in slot 2, slots 3 and 4 empty. Every written step in order, random extra waits before the jump and in the menu, and a random Reset aimed at the good moment with a 12 ms spread (standard deviation). One run per version, so the try counts are examples, not odds.

| | JP 1.0 | US |
|---|---|---|
| First hit | try 11 | try 12 |
| Unchanged | 6 | 6 |
| Erased | 1 | 1 |
| LV 5, 3 stars (too late) | 3 | 4 |
| 012 put back from slot 3 | 4 times, all fine | 5 times, all fine |
| Hit saved in slot 4, still there after a reset | yes | yes |

The spare 012 made in slot 3 has the same first 207 bytes as the original, so the trade still matches it. No written step had to change.

## First hit on real hardware (Dec 25 2026)
ChessScholar, by hand, JP 1.0 on a flash cart: slot 1 showed LV 5 with 2 stars after the Reset. One hit, not 3 in a row. The number of tries is not known yet, and slot 1 has not been compared byte for byte with the emulator hit yet. Before this, unchanged and erased slots were also seen on the console.
