# Page 2 FP cost in battle (Dec 24 2026). Headless Snes9x, JP 1.0 + US. Everything here is FORCED (moves, FP, HP edited)

Log entry:
- FORCED (JP 1.0 + US, one run each): with 7+ moves, a page 2 move in battle is charged the FP of the page 1 move in the same row, with no stop at 0. Save 013, Mallow with Poison Gas first and Shocker 7th: 20 FP -> 10 (shown cost 8), 8 FP -> 254, and 254 is kept after the fight. Control with Shocker 6th on page 1: 20 -> 12 (JP). The wrong charge is KNOWN (2021 route notes); the wrap was not found in the places searched.
  254 FP: every special refused in battle until FP is 127 + cost or less; menu HP Rain works (254 -> 252 -> 250 -> 248); Honey Syrup makes it 8; a Flower Jar refills it to the new max; a level-up leaves it. Lowest level by the learn table: Mallow at 12. Inputs and scripts: glitch-research/fp-battle-2026-12-24.

## Inputs
State: smrpg-glitch-fuzzer/states/JP_013.st or US_013.st. Edits before walking: 7F:F860-F863 = 00 20 EC 01, 7F:F8B1 = 20 or 8, 7F:F8B2 = 30, HP and max HP of Mario, Geno, Mallow = 999.
Walk to the fight (direction, frames held; 2 frames released after each):
U 4, RD 4, LU 40, LU 40, D 4, LU 4, LD 40, R 40, RD 12, L 24, R 4, R 4, LD 12, LD 4, D 40, LU 12, RU 12, D 40, RD 4, LD 4, U 24, L 24, LD 12, RD 24, LU 40, R 40, D 40, LD 12, RU 24, L 40, L 12, LD 24, LU 4, LU 4, RD 40, U 12, D 4, D 12, LD 24, RU 40, RD 4, LD 12, D 40, R 40, RU 12, LD 40, RU 40, RU 4, RU 40
Fight: Mario and Geno defend (B, B). Mallow: Y, Right, wait 30, Y (Shocker), Y (target). Then A until the fight is won.
Rerun: python fp4.py JP 20 8 20c (20c = control). Battle, syrup and level-up at 254: python use254.py JP battle. Menu syrup: python use254.py JP menu. Page 1 move, HP Rain and flower: python use254c.py JP. Needs snes9x_libretro.dll one folder above the scripts, and an out folder.

## Code (US; JP charge is the same at C1:5EC0)
- Usable flag: C1:669B FP minus the move's own cost, signed (BPL). Checked by full list position $0539 (C1:5EA0).
- Charge: C1:5ED4-5EEC, cost table $7090 indexed by the row $055C + $7000 ($7000 read 0 around the pick), 8-bit subtract, no limit.
- FP back to the save block: C2:927E, no limit. Battle syrup: C2:C052, 8-bit add, then a signed compare with max. Menu cast check: C3:34B3, unsigned, so 254 passes.

## Route on paper (not run)
Lowest is level 12, not 14: Mallow at level 8 in Geno's spot (Geno Boost), 10 in his own (Shocker), 11 in Geno's (Geno Whirl), 12 in Bowser's (Poison Gas). 8, 11 and 12 must happen during a Super Star after a swap. Without Geno Boost it is 14 (1,640 EXP), and the practice saves have Mallow at 1,075 before the last star (Volcano).
EXP needed: 402, 700, 890, 1,110. Practice saves: Mallow 209 before the Sea star and 321 after; 602 before the Land's End stars and 895 after both; 986 before the Nimbus star and 1,075 after.
So he needs about 81 extra EXP before the Sea star, then at most 18 kills with the first Land's End star (11 EXP each) so level 11 waits for the second one, then level 12 comes in the Nimbus star. Assumes all of the +112 at the Sea comes from the star.
Mallow at 12 is also the first time anyone can have 7 moves, so this can't come before the pause menu FP wrap if that one works with Mallow's 7th move (only tested on Peach).

## Online check
Three web searches, plus MarioWiki glitch list (cut off, about 40,000 of 62,581 characters read), TASVideos SMRPG page, Google Sites speedrun pages (main, Misc. Game Mechanics, Level Up Bonuses). Not readable: Game8 glitch article and speedrun.com guides (403), TCRF (served no game content).
Not checked: Discord, videos, forums beyond the search results.
