# Steps: 015 over 012, the wide window that proves a cut by hand (JP 1.0)

Answers: how to get a cut save by hand with a 2 ms window. **It does not open Swap.**
Label: HUMAN, 1 hit, not 3 in a row (real console, flash cart, Dec 25 2026). Emulator: REAL on JP 1.0 and US, 3 of 3 each from power-on. No separate disproof run.
A hit gives the party, items and coins of 015 (Mario LV 5, Mallow LV 5, Geno LV 7, 804 coins) with the story of 012.

## Set up once
Presets: untouched 012 in slot 1 (LV 4, 2 stars, 644 coins), untouched 015 in slot 2 (LV 5, 3 stars, 823 coins).
1. Load 012 and save it in slot 3 right away. That is the spare; never save over it.
2. Reset, load 015, leave the inn, go up-left to the next house, the item shop.
3. かいもの (Buy, 1st line): the last item, メイプルシロップ (Maple Syrup), 30 coins. Left: **793**.
4. うる / そうびひん (Sell equipment, 3rd line): ばっちいパンツ (Work Pants), the 4th item, 11 coins. Left: **804**.
5. Don't sleep, fight or change anything else. Back at the inn block, save in slot 2.

Plain 015 is 38 too low at every working spot, so without the trade no moment can work. The trade adds exactly 38.

## One try
1. Load slot 2. Hold Up and press B while holding it. B alone misses the block. When and how you jump doesn't matter.
2. Left once, to slot 1. A once. The hand is on いいえ (No, lower line).
3. Up once, to はい (Yes, upper line). Stop and get ready.
4. A, then the console's Reset button **27.3 to 29.3 ms after the game reads A**. Aim for about 37 ms between the presses; 29 to 44 is equally good.

| Slot 1 on file select | Cursor | Meaning | Next |
|---|---|---|---|
| LV 4, 2 stars | on slot 2 | Reset before the save started | Try again, later |
| LV 4, 2 stars | on slot 1 | Too early | Nothing is damaged. A touch later |
| Erased | on slot 1 | Off by less than 3 ms, either side | Put 012 back |
| **LV 5, 2 stars** | on slot 1 | **Hit** | Photo, then load it and save on slot 4 |
| LV 5, 3 stars | on slot 1 | Too late | Put 012 back, a touch sooner |

**Put 012 back:** load slot 3, hold Up and press B, save over slot 1 (an erased slot doesn't ask), Reset.

## Odds and windows
- 769 cuts, 1.9 ms. Reset in the 2nd frame after A at instruction 9328-10096 (JP) or 8990-9758 (US).
- About 1 in 15 to 50 by hand (calculated). At a steady 37 ms about 40% unchanged, 20% erased, 12% hits, 27% too late.
- Played from the plain presets with about 12 ms of random error: hit on try 11 (JP) and try 12 (US).

## IDEA with 999 coins, calculated, not run
No gear, no items and 999 coins in both files does not match: 015 ends up exactly 38 too high. It works if 012 has 999 coins and 015 has 961: from 999, buy 2 Mid Mushrooms and 1 Punch Glove and sell all three back. Window still 769 cuts.

- Original cartridge: the windows stay the same, the trade does not. It only fits these two presets.
- After a hit the Bambino Bomb is missing from the bag. The script for the bombable wall only checks story flags, so it should still work (not played).
- Working folder: `save-reset-2026-12-24/moleville-012-015`.

