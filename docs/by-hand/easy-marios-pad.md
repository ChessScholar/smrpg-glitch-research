# Easy mixed save at Mario's Pad, from two New Games (JP 1.0)

Answers: the simplest Reset practice that needs no presets. **No Swap and no skip.** Good for training the rhythm.
Picture of early, hit, late: ![early, on time, late](../../images/early_on_time_late.png)

## Status
REAL in emulators, meant for HUMAN: 3 of 3 rounds from power-on, hits after 1, 8 and 8 tries. No disproof run, no console try.
| Reset timing (A to Reset about 36 ms) | Hits |
|---|---|
| spread 10 ms | 147 of 1,800 (1 in 12) |
| spread 20 ms | 56 of 1,400 (1 in 25) |
About half a minute a try. Perfect hands would hit about 1 in 8. **Erases slots 1, 2 and 3.**

## Steps in short
1. **First file (about 20 min).** New Game, mash A for the name (あ 8 times). Toad's two questions: しってる (I know, lower line) both times, 4 mushrooms. Beat the Hammer Bros, open no treasure boxes, count uses of Jump, at level 2 pick HP, don't go above level 2. In the Mushroom Kingdom item shop sell every item (Flower Set = 300 coins), buy nothing, leave the Hammer in the bag. Save at the inn box in slot 1 and slot 3.
2. **Find the letter:** coins + EXP + half the Jumps used (rounded up) + 26 if level 2. Each sum has its own letter (the full chart is not in this repository; 320 = セ ... 436 = ポ; example 325 + 14 + 1 = 340 = ネ).
3. **Second file (about 8 min).** Reset, New Game, name がが + that letter. Play until you are back home, save at Mario's Pad in slot 2.
4. **Each try:** load slot 2, hold Up and mash B until the save screen opens. Slot 1, A, Up to はい (Yes), A, Reset right behind it.

| Slot 1 shows | Meaning | Next |
|---|---|---|
| ああああああああ + キノコ城 (Mushroom Castle) | too early | again, a touch later |
| がが + letter + キノコ城 | **hit** | load it: a new level 1 Mario in the inn, past the Hammer Bros |
| がが + letter + マリオの家 (Mario's house) | too late | load slot 3 and save over slot 1 the same way; a hit then shows ああああああああ + マリオの家 |
| nothing | close | load slot 3, save slot 1 normally, start again |

## Facts from the work
- Mario's stats are identical in every New Game, only the name differs. The name letter fixes the total.
- Saving both files at Mario's Pad would add only about 0.1 ms and hide the hit. So the first file is saved at the inn.
- Not tested: other level-up bonuses, wearing the Hammer, treasure boxes, a console.

