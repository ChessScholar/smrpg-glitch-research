# Swap screen with no Bowser in the party, one Reset, by hand (JP 1.0, 2026-12-25)

Goal: file 015 (Mario, Mallow, Geno, no Swap) saved over 016 (from after Bowser joined), Reset during the save.
Result: the party of 015 with the Swap command of 016. The three items of the two versions below were played in BizHawk 2.11.1 (SubBSNESv115+) with a real mid-frame reset, buttons only, from the plain presets. US not tested.
Label: REAL needs 3 in a row, so both versions are still "worked, one hit each". Resets were aimed near the window by a script.

## Version A: 3 items thrown away (SWAP_015_over_016_3ITEMS_READY.srm)
- 016: throw away こんぺいとう (id 83) and レッドヨッシーエキス (6B). 015: throw away one リフレッシュジュース (67). Then hold Up from the load and tap B into the block, save on the file's own slot.
- Passing cuts 3C7 to 3D4 with any jump height (14 cuts), 3C7 to 401 when the jump heights (byte 3D4) match (58 cuts, 29.26 to 29.41 ms after the game reads A). Hit on try 3.

## Version B: same, plus the hidden box (SWAP_015_over_016_WIDE_READY.srm)
- Bytes 401 to 405 are leftovers ($7011 to $7015) that differ between the presets. Opening the same hidden box in both files makes them equal (00 05 80 06 80 0A at $7010).
- Box: Booster Pass (イガ谷) area 1, room 100, on the cactus on the plateau above the entrance, event 2306, flag 7059.2. Max FP goes 15 to 16. Route picture: box_trip.png. Winning a fight would break the trade (EXP).
- Then camera recipe: from the inn door Up-Left to the stop (27,106), Left to the stop (21,109), Right to the stop beside the block (42,109), B while leaning Right 6 to 11 frames. Camera is always 50FA, D0FF. After a reload with Up held it is 50FA, C0FF.
- Passing cuts 3C7 to 443: 125 reset points in a row (10094 to 10218), 0.32 ms, 29.26 to 29.58 ms, no gaps in 14 sampled points. Hit on try 2.

## Slots in both .srm files
1, 3, 4 = 016 (spares with different jump heights), 2 = 015. Load 2, jump, save over 1, 3 or 4.

## Facts that carry over
- Camera: 16 units = 1 pixel, with a dead zone. Loading restores the saved camera. After one Up-held jump and a save, later loads with Up held do not move it. Walking changes it unless the wall recipe is used.
- Jump height follows the bob of the block, so it can't be made automatic. Holding B through the load does nothing, and cancelling the save menu with B held does not jump again.
- Rose Town innkeeper script (289, C7 line): DEAD for making 401-405 equal, the line only runs in a story scene.
- Same window without a second preset: preset 015 alone.

## Scripts (scripts\)
wv1 to wv4 = saves, window measurement; wv5 = played tries; tr2 and gb4 = way to the box and back; wall.lua = camera recipe; ra.lua = random timing run on the 015-alone cards.

## Measured hit rate, preset 015 alone (JP 1.0, BizHawk, 2026-12-25)
Cards from the Swap by hand tests (829 and 760 coins, same checksum trade as 823 and 754). Each jump was a new random jump (Up held, B aimed 7 frames after landing), then 120 random Resets were taken from that same moment, aimed at 37.7 ms between presses with a spread of 10 ms (standard deviation) plus the random frame phase.
| Jump timing | Jumps | Resets | Hits | Rate | 95% range |
|---|---|---|---|---|---|
| within about 2 frames (33 ms) | 97 | 11,640 | 48 | 1 in 242 | 1 in 179 to 364 |
| within about 5 frames (83 ms) | 91 | 10,920 | 31 | 1 in 352 | 1 in 232 to 642 |
Other results: too early 41%, erased 17%, too late 41%. Hits per erased slot: 1 per 42 (steady) or 1 per 61 (loose). That ratio hardly depends on how well the Reset is timed, so it is the best thing to count by hand.
Hit times 29.245 to 29.597 ms. Matching heights gave 58 of the 79 hits in 40 of 188 jumps. The most common new height is 45 (57 of 97 steady jumps).
28 outcomes, 10 of them hits, were checked by letting the emulated console boot to file select and loading the file: all agreed with the checksum test.
Limits: emulator only, the finger model is a guess, jumps were reused 120 times each (the ranges above allow for that).
