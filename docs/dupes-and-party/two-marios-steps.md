# Two Marios in the party (JP 1.0)

You press Reset during a save so Bowser's scene at Booster Tower can play again. A party of 6 or more only saves 5 members. After loading, the 6th member comes back as マリオ (Mario).

Slots on file select: 1 top left, 2 top right, 3 bottom left, 4 bottom right.

**Corner save:** in the Moleville inn room, walk out and back in. Tap Up briefly, hold Left until Mario stops, hold Up until he stops, then Left and Up once more. Keep holding Up and press B just as the save block starts to come down from its top. Save.

**Quick jump:** load a slot while holding Up. Press B about 0.1 seconds after Mario lands.

## Part 1. Save from before Bowser joins
1. Put preset 015 in slot 1 and load it. Cross Booster Pass without a fight until you are on the map. Go back to the Moleville inn.
2. Corner save on slot 1. Reset.
3. Load slot 1, quick jump, save on slot 3. Reset. Do the same for slot 4.
4. Load slot 3, quick jump, save on slot 1. Reset. All three copies now match.

## Part 2. Save from after Bowser joins
1. Load slot 1. Go to Booster Tower, press A at the door, walk away and play Bowser's scene.
2. Go to the Moleville item shop with 823 coins:
   - かいもの (Buy, 1st line): ばっちりパンツ (Mega Pants), 6th in the list. 801 coins left.
   - かいもの (Buy): メイプルシロップ (Maple Syrup), 9th in the list. 771 coins left.
   - うる / そうびひん (Sell equipment, 3rd line): ふつうのつなぎ (Shirt), 3rd in the list. 774 coins left.
3. Corner save on slot 2. Reset.

## Part 3. The first Reset (0.85 ms long)
1. Load slot 2 and do the quick jump. Move to slot 1, press A, then Up to はい (Yes, upper line).
2. Press A, then the Reset button about 35 to 38 ms later.
3. Look at slot 1:
   - **Empty:** load slot 3, quick jump, save on slot 1, Reset, try again.
   - **Not empty:** load it and press X. No いれかえ (Swap, last line of the top right box) means too early, so try again. If it is there, go to Booster Tower. **Door closed = hit. Door open = too late**, so put slot 1 back from slot 3.
4. After a hit, play Bowser's scene again. You now have two クッパ (Bowser) and 5 members.

## Part 4. Get a 6th member (pick one)
**A. Keep playing the story, no more Resets.** Peach joins as number 6 after the cake fight at Marrymore.

**B. A second Reset (1.2 ms long), no story needed.**
1. Go to the Moleville item shop with 774 coins:
   - かいもの (Buy): フィンガーショット (Finger Shot), 2nd in the list. 724 coins left.
   - かいもの (Buy): メイプルシロップ (Maple Syrup), 9th in the list. 694 coins left.
   - うる / そうびひん (Sell equipment): ばっちいパンツ (Work Pants), 5th in the list. 705 coins left.
2. Corner save on slot 2. Reset.
3. Load slot 1 (the hit), quick jump, save on slot 3. Reset. Do the same for slot 4, then once more on slot 1.
4. Same tries as Part 3. A hit shows 5 members in いれかえ (Swap) and a closed Tower door.
5. Play Bowser's scene a third time. You now have 6 members.

## Part 5. Two Marios in front
In いれかえ (Swap), the left column holds members 1 to 3 and the right column holds members 4 to 6, both from top to bottom. Only the last one (bottom right) turns into Mario when you save and load.

**After route A (Peach):**
1. Before you save, trade Peach (ピーチ, bottom right) with the second クッパ (Bowser). Now the extra Bowser is last.
2. Save, Reset, load. The extra Bowser is now マリオ (Mario), and everyone else is still there.
3. Trade the 2nd member (left column, under Mario) with that Mario. Both Marios are in front.
4. Before every save, put the extra Mario back in the last place, or whoever is there turns into Mario.

**After route B (second Reset):**
1. Save, Reset, load. The last one is now マリオ (Mario).
2. Trade him with the クッパ (Bowser) above him.
3. Trade the 2nd member (left column, under Mario) with that Mario. Both Marios are in front, and only the extra Bowser is in the last place. Save whenever you like.

## Your own file instead of preset 015
The coins and items to trade are different then. The first trade has to be worked out for your own save (see `docs/save-cut/how-a-cut-works.md` for the total). You need a save from before Bowser joins, so this has to be set up before Booster Tower.

## What was tested
- Route B: 3 of 3 full runs from preset 015 in emulators, buttons and real Resets only. A script aimed the Resets.
- Route A: only tested with an edited save up to Peach joining as number 6. The Mushroom Kingdom scene, where she leaves and comes back, was only read in the game's code.
- Nobody has done either route by hand yet.
