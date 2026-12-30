# Steps: Swap from a New Game, no presets (JP 1.0)

Answers: the full step list from a New Game to a Swap hit, with or without a timed jump.
Label, both versions: REAL for the Reset step only, TOOL-ONLY so far. 3 of 3 rounds in BizHawk, Resets aimed by script at 29.0-29.8 ms (timed jump: hits on tries 1, 16 and 1; no timed jump: tries 5, 9 and 10). One playthrough only, walks joined with save states. No separate disproof run, no console try. US not tested, expected similar.
Odds by hand (calculated): timed jump 1 in 190 to 350, no timed jump about 1 in 260.

The steps below are the version with **no timed jump** (newest). For the timed jump, change only this in part 6: load the slot, hold Up the whole time and press B once, about 0.1 s after Mario lands, just as the block starts to come down from its top. The two saves are the same, so the two ways can be mixed.

You need two saves from the same playthrough: one from before Bowser joins and one from after. Then you save the first over the second and press Reset partway. The result has your party without Bowser, but the Swap command is on.

Bowser joining adds 3 to the total the game checks. A small shop trade takes exactly 3 away. It works with any levels, items or equipment, as long as your coins are in the right range (part 2).

Slots on file select: 1 top left, 2 top right, 3 bottom left, 4 bottom right.

## Part 1. New Game to Moleville
Play however you like. Nothing has to be bought or picked up for this. Finish the Moleville mines (Punchinello and the mine cart). Don't go to Booster Tower yet.

You need two free spaces in the equipment bag.

## Part 2. Set your coins, then make the first save
1. Go to the Moleville item shop. Your coins must be **256 to 302, 512 to 558, or 768 to 814**.
2. If you have too many, buy an item and sell it back. Each time you lose half its price:

| Item | Line in the buy list | Coins lost |
|---|---|---|
| スーパーキノコ (Mid Mushroom) | 8th | 10 |
| ばっちりマント (Mega Cape) | 5th | 11 |
| メイプルシロップ (Maple Syrup) | 9th | 15 |
| パンチグローブ (Punch Glove) | 1st | 18 |
| シンバル (Cymbals) | 3rd | 21 |
| フィンガーショット (Finger Shot) | 2nd | 25 |

3. Write down your coins.
4. Go to Mario's Pad. On the map from Moleville: Right, A, Right, Right, Up, Right, Up, Up, A, Up, Left, A.
5. Inside, hold Up about 1.5 seconds, then hold Left until Mario is clearly to the **left** of the save block. Come back in front of the block, stay a little below it so there is a gap, then hold Up and press B once ([picture](../../images/pad_block.png)). The exact spot and the timing don't matter. If Mario misses, step back down so there is a gap again, and jump again.
6. Save on **slot 2**.

## Part 3. Bowser joins
From here until part 5, **don't fight, don't open boxes, don't use items, don't sleep at an inn and don't change equipment**. If an enemy touches you, press Reset, load slot 2 and start this part again.

1. Leave Mario's Pad. On the map: Right, Down, Right, A, Down, Left, Down, Left, Left, Left, A, then Left to Booster Pass, A.
2. Walk through both parts of Booster Pass. On the map, Left to Booster Tower, A.
3. Walk up to the tower door and press A. Go back toward the entrance, and Bowser joins.
4. The game asks せつめいを聞きますか？ (Do you want an explanation?). Pick the lower line, 聞かなくていい (No need).
5. Walk out to the map.

## Part 4. The trade
On the map: Right, Right, A for Moleville. In the same shop:
1. かいもの (Buy, 1st line): buy one ばっちりマント (Mega Cape), 5th in the list, 22 coins.
2. Buy one フィンガーショット (Finger Shot), 2nd in the list, 50 coins.
3. うる / そうびひん (Sell equipment, 3rd line): sell one フィンガーショット (Finger Shot). The price says 25.

You must have exactly **47 coins fewer** than you wrote down. If not, press Reset and start again from slot 2.

## Part 5. The second save
1. Go to Mario's Pad and do the same walk: left of the block first, then back in front with a gap, then Up and B once.
2. Save on **slot 3**.

Never save on slots 2 and 3 again. Slot 1 is the one you'll cut.

## Part 6. One try
1. Load slot 3. Hold Up and mash B until Mario hits the block, then stop mashing. You have almost 2 seconds before another B would close the save menu. Save on slot 1. Press Reset.
2. Load slot 2. Hold Up and mash B the same way. Pick slot 1, press A, then Up to はい (Yes, the upper line).
3. Press A, then Reset about 37 ms later. Any gap from 30 to 45 ms is about equally good. The exact window is 29.26 to 29.58 ms after the game reads A.
4. If slot 1 isn't empty, load it and press X. Swap is いれかえ, the last line of the top right box.

| Coins in slot 1 | Swap | Result |
|---|---|---|
| your number | there | **Hit** |
| your number minus 47 | there | Too early. Go back to step 2 |
| your number | missing | Too late. Go back to step 1 |
| slot is empty | | Close miss. Go back to step 1 |

Expect about 1 hit in 260 tries (calculated). With the timed jump it is about 1 in 200, so mashing costs about a quarter more tries. You can switch between the two at any time with the same saves.

If you ever save on slot 2 or 3 by accident, make that save again from its part of the route.

## Facts behind it
- 125 cuts, 3C7-443. Bowser joining adds 3 to the total; the trade takes 3 away.
- Run on ChessScholar's "Up to KGGG" movie, 554 to 507 coins. That the trade fits other playthroughs is calculated.
- The two saves need the walk left of the block and a jump from a gap: camera right in 81 of 82 saves. The miss came from mashing instead of one jump. Going straight to the block was wrong in 14 of 24. A miss there can't be seen on screen.
- After a load, presses before frame 224 after picking the file are ignored, so mashing gives heights 49 47 46 45 45 45 46 47 49. Heights matched in 92 of 324 pairs (0.28).
- Up must be held: without it Mario never hits the block (0 of 42). B can go on for 110 frames after the hit before it closes the save menu.
- Steps 2 to 6 took about 5 minutes of game time with the script.
- Dropped: buying and reselling one Pick Me Up in the Mushroom Kingdom, because a walking Toad there can make the window a third smaller.
- Working folders: `save-reset-2026-12-24/no-jump-timing-2026-12-25` and `new-game-no-presets-2026-12-25`.

