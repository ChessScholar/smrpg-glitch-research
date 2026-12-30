# Setups that were dropped, with full steps (JP 1.0)

Answers: how 015 over 016 was done by hand, how the Tower route goes. Dropped because 015 alone is as wide and simpler, **not because they failed.**

## 1. 015 over 016 (Swap with Mario, Mallow, Geno)
Status: the plain version (57 stopping points, 0.14 ms) is REAL, TOOL-ONLY, held a disproof check. Versions A and B are NOT REAL YET, one hit each with aimed Resets. All odds calculated.
| Version | Window | Odds | Needs |
|---|---|---|---|
| A (throw away 3 items) | 0.15 ms (58 points), 0.04 ms without equal heights | 1 in 400 to 700 | never walk after loading |
| B (A plus the hidden Booster Pass box in both files) | 0.32 ms (125 points) | 1 in 200 to 400 | equal camera and heights |
An older shop version (016 at 801 coins, 10:02 Dec 25) was withdrawn: walking changed the camera bytes.
Check a hit with カエルコイン (Frog Coins) plus いれかえ (Swap), not by counting members: the menu shows 3 people either way.

### Steps
> Played in the emulator from the two plain presets, with random tapping: the third try hit. Those three Resets were aimed near the right moment on purpose, so that isn't a hit rate. Start from untouched presets. JP 1.0 only.
>
> **Start:** 016 in slot 1 and 015 in slot 2. Other slots work too, you just swap the numbers.
>
> **Two rules**
> - **Never walk.** After loading, only use the menu and the jump.
> - **The jump:** hold Up, press B, and **keep holding Up until the screen goes black**.
>
> **A. 016 (once): throw away 2 items**
> 1. Load slot 1. Press X, then A on アイテム.
> 2. Go down to **こんぺいとう**, the last line. Press A to pick it up, Right for the other page, move to **ゴミばこ**, and press A to throw it away.
> 3. Close the menu with B, open it again, and do the same with **レッドヨッシーエキス**, the 10th line.
> 4. Close the menu, jump, and save on slot 1.
>
> **B. 015 (once): throw away 1 item**
> 1. Reset and load slot 2. Throw away one **リフレッシュジュース** (there are 3, lines 6 to 8).
> 2. Close the menu, jump, and save on slot 2.
>
> **C. Set the jump height in 016**
> 1. Reset and load slot 1. Hold Up while it loads and tap B 8 to 10 times a second, so Mario jumps as soon as he can. Keep holding Up until black.
> 2. Save on slot 1. Reset, then do it again for slot 3 and again for slot 4.
>
> **D. One try**
> 1. Reset and load slot 2, with the same tapping jump as in C.
> 2. Go to slot 1, press A, then Up to はい.
> 3. Press A, then Reset. A hit is **29.26 to 29.41 ms** after the game reads A. That is about 37 ms between presses, and anything from 30 to 45 is equally good.
>
> **E. Check it:** load slot 1 and press X.
>
> | カエルコイン | いれかえ (Swap) | Result |
> |---|---|---|
> | 13 | yes | **HIT.** Save it on another slot |
> | 14 | yes | Too early. Slot 1 is still good, repeat D |
> | 13 | no | Too late. Try slot 3 or 4 next |
> | slot is empty | | Close. Try slot 3 or 4 next |
>
> Always keep one untouched 016. When you run low, load it and redo C.
>
> **Odds (calculated):** about 1 in 400 to 700 per try. The full window needs both jumps to match, about 1 time in 4. When they don't, a small part of it (0.04 ms) still works.

Camera notes for these steps:

> There is a jump where the camera doesn't move at all, and the steps already end up there. Measured in both files:
>
> | File | Jump | Camera during the jump |
> |---|---|---|
> | 016, untouched preset | Up held until black | scrolls up 3.5 pixels |
> | 015, untouched preset | Up held until black | scrolls up 2 pixels |
> | Either preset | Up let go right after takeoff | stays put, but the two files don't match |
> | 016 or 015, saved once with Up held until black (A4, B2) | any jump that reaches the block | **doesn't move at all** |
>
> So the steps stay the same, and you get a check you can see:
>
> 1. In **A4 and B2** the camera scrolls up only 2 to 3.5 pixels, so it's easy to miss. That's the last time it moves. Holding Up for the first quarter second of the jump was already enough.
> 2. In **C and D** the camera should stay completely still from landing until black. Up can be let go early there.
> 3. If it moves in C or D, that save's camera was off. Jump with Up held until black, save it on the same slot, and carry on.
>
> What counts is that both saves store the same camera, not that it moves. The 3 thrown-away items work for any camera position, as long as it's the same in both files. If the cameras differ, only the first quarter of the window can still hit.
>
> Walking is still out. It shifts the camera sideways, and re-saving with Up held didn't fix that in the tests.
>


A wider version (B), with one extra trip:

> **The Swap window is now twice as wide: 29.26 to 29.58 ms (0.32 ms, was 0.15).** It takes one short trip in each file. Walked in both files with random tapping, hit on the second try with aimed Resets, so that's not a hit rate.
>
> By hand, calculated: about **1 in 200 to 400** per try, instead of 400 to 700. JP 1.0 only.
>
> **Add this after steps A and B, once in 016 and once in 015.**
>
> 1. Load the file and leave Moleville. On the map press Left to **イガ谷** (Booster Pass) and go in.
> 2. Jump on the low rock at the top left, then on top of the wall.
> 3. Drop into the strip behind the wall and go right a little. Jump on the step next to the cactus, then up left to the grass.
> 4. Get on the cactus there and jump straight up twice. The first jump shows a hidden box, the second opens it. Max flowers go to 16.
> 5. Walk back out. **If you touch an enemy, reset and redo the trip**, because the fight can change numbers that have to match.
> 6. Go back into the Moleville inn. Hold **Up-Left** until Mario stops, then **Left** until he stops, then **Right** until he stops beside the block.
> 7. Press B and lean **Right** for a moment, so he hits the block from there. Save on the file's own slot.
>
> Step 6 puts the camera in the same place every time, so you can walk as much as you like before it.
>
> **Then continue as before:** redo step C for slots 1, 3 and 4 from the new 016, because the old spares no longer match. Steps D and E don't change: same rhythm, about 37 ms, and a hit still shows カエルコイン 13 with いれかえ. フラワー should read 15/16 in both files.
>
> The full window still needs both tapping jumps to match, about 1 time in 3 in the test runs.

Note on "Walking is still out": step 6 of version B replaces it (the stop beside the block fixes the camera).

To throw an item away: X, A on アイテム (Items, top line), A on the item so the hand holds it, Right to the second page, down to ゴミばこ (Trash can), A.

## 2. Tower route: Bowser joins twice and is swapped out (preset 015 only)
Status: both Resets and the party of 6 worked in 4 full runs with aimed Resets. The last part, no Bowser left, has one full run. Ends with 6 members, so **the endless cursor does not work.** About 159 tries (1 in 95, then 1 in 64, measured) and about the same time as 015 alone.
Slots: 1 top left, 2 top right, 3 bottom left, 4 bottom right.

**Corner save:** walk out of the inn room and back in, tap Up briefly, hold Left until Mario stops, hold Up until he stops, then Left and Up once more. Keep holding Up and press B just as the block starts to come down from its top. Save.
**Quick jump:** load a slot holding Up the whole time, press B about 0.1 s after Mario lands.

### Part 1. Before-Bowser save
1. Put preset 015 in slot 1 and load it. Cross Booster Pass without a fight until you are on the map, then go back to the Moleville inn.
2. Corner save on slot 1. Reset.
3. Load slot 1, quick jump, save on slot 3. Reset. The same again for slot 4.

### Part 2. After-Bowser save
1. Load slot 1. Go to Booster Tower, press A at the door, walk away and play Bowser's scene.
2. Moleville item shop, 823 coins:
   - かいもの (Buy, 1st line): 6th in the list, ばっちりパンツ (Mega Pants), 22 coins. Left: **801**
   - かいもの (Buy): 9th in the list, メイプルシロップ (Maple Syrup), 30 coins. Left: **771**
   - うる / そうびひん (Sell equipment, 3rd line): 3rd in the list, ふつうのつなぎ (Shirt), 3 coins. Left: **774**
3. Corner save on slot 2. Reset.

### Part 3. First Reset (window 29.62 to 30.46 ms after the game reads A)
1. Load slot 2, quick jump, move to slot 1, A, Up to はい (Yes, upper line), A, then Reset about 35 to 38 ms later.
2. Slot 1 empty: load slot 3, quick jump, save on slot 1, Reset, try again.
3. Slot 1 not empty: load it and press X. No いれかえ (Swap): too early, try again. いれかえ (Swap) is there: go to Booster Tower and look at the door. **Closed = hit. Open = too late**, so put slot 1 back from slot 3.

### Part 4. Second Reset (window 29.26 to 30.46 ms)
1. You are at the Tower with the hit loaded. Play the scene again: party of 5. Don't save on slot 1.
2. Moleville item shop, 774 coins:
   - かいもの (Buy): 2nd, フィンガーショット (Finger Shot), 50 coins. Left: **724**
   - かいもの (Buy): 9th, メイプルシロップ (Maple Syrup), 30 coins. Left: **694**
   - うる / そうびひん (Sell equipment): 5th, ばっちいパンツ (Work Pants), 11 coins. Left: **705**
3. Corner save on slot 2. Reset.
4. Load slot 1, quick jump, save on slot 3. Reset. Again for slot 4, then once more on slot 1. The first hit is now in three slots.
5. Same tries as Part 3. A hit has 5 members on the いれかえ (Swap) screen and a closed Tower door.

### Part 5. Throw Bowser out
1. Play the scene a third time: party of 6. Back to the inn, save on slot 1, Reset, load it. The 6th member is now Mario.
2. X, いれかえ (Swap). Trade the 2nd member with a クッパ (Bowser), then trade him from 2nd place with the last member (bottom right). Save on slot 1, Reset, load.
3. Do step 2 once more. No Bowser is left.

