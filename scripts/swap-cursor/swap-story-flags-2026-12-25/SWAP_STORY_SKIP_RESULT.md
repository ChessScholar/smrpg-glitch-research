# Swap screen sets story flags: Moleville to Smithy's Factory. Dec 25 2026. Headless Snes9x, JP 1.0 + US
Update Dec 25, later: a 279-press list replaces the 389-press one, and the hand is visible (it wraps every 16 presses). See `credits-warp-2026-12-25\CREDITS_WARP_RESULT.md` and `JP_SWAP_ROUTES_GUIDE.html` in the project folder.
Answer: yes, the swapped bytes are used after the menu closes, and one use is a big story skip.
From the reset card (Mario 5, Mallow 5, Geno 7, Swap command, Moleville inn) two swaps in one menu visit open Bowser's Keep (final visit) and Smithy's Factory on the world map. The party and the bag do not change.

## How sure
- Buttons only from the card, fixed button list, three rhythms on JP and three on US: 6 of 6 reached the Factory (room 15E).
- Control (menu opened and closed, no swap): neither stop could be reached.
- Saved at the Moleville block, power cycled, loaded, walked to the Factory again: worked on JP and US.
- NOT REAL yet. The card was rebuilt by joining two buttons-only saves (015 over 016 at byte 427), not made by a reset in this run. Needs one run from the real reset, and a separate check.
- The reset is TOOL-ONLY. Everything after it has no tight timing, but the cursor is off screen and holding Down does not repeat, so 224 + 55 + 58 + 52 presses must be counted.

## Inputs after loading the card
1. X, choose Swap, A.
2. Right, Down x224, Left, A, Right, Up x55, A. (spot 225 with spot 172)
3. Down x58, Left, A, Right, Up x52, A. (spot 228 with spot 178) Then B, B.
4. Leave the inn and town. Map: Right, A, Right, then A to enter Rose Town. Walk straight back out.
5. Map: Right, Up, Right x3, A, Up, Left, Up, A, Up. This is Bowser's Keep. A to enter, talk, walk straight back out.
6. Map: Up, A. Smithy's Factory.
Do steps 2 and 3 in the Moleville inn room with the save block: the numbers come from that room's map tiles.

## Why it works
- 7E:3000 is a table with one 2-byte number per room: where that room's "object is here" bits start. No limit is checked. The menu copies it away and back, so a block swapped into spots 171 to 178 stays in it until the game is loaded again.
- Scripts that show an object set bit (table[room] + object number) counted from 40:2D20. Numbers from 1900 (hex) up land on the story flags at 40:3040.
- Picking a spot in the left column after scrolling the right one lets you swap any two spots, so the party is not touched. Spots 225 and 228 hold map tile numbers such as 1A85 and 1A84.
- Rose Town's entry script (event 556) shows objects in room 057. With 1A85 there it sets 7070.7, the path from Vista Hill to Bowser's Keep.
- The Keep's exit script (event 2149) shows objects in room 1DE. With 1A84 there it sets 7070.5, the path to the Factory.

## Also seen
- With a member's own stats: Geno (attack 65, defense 26) in spot 174, then leaving Mushroom Way, set 7068.3 to 7069.0, as predicted. Control set none. JP and US.
- Extra flags set on this route, effect unknown: 7070.6, 7071.0-2, 704B.7 to 704C.4, 7074.4 to 7075.1.

## Not tested
Finishing the Factory or the last bosses, whether a script there needs a flag from the skipped part, the real reset, an accurate core, a console, other rooms' tile numbers (which could reach other flags), spots 179-202 and 243-248.

## Log entries
- Buttons only from a rebuilt reset card, TOOL-ONLY because of the reset (JP 1.0 + US, 6 of 6): the swap screen can set chosen story flags. Two swaps in the Moleville inn open Bowser's Keep (final visit) and Smithy's Factory; survives save + reload.
  Card: 015 over 016 cut at 427. Swap spot 225 with 172 and 228 with 178, visit Rose Town, then the Keep, then map Up. Cause: 7E:3000 room table has no limit. Not REAL yet: needs the real reset and a disproof.
