# Super Star party swap: inputs for a fresh check
Claim: a member who levels up from Super Star EXP gets the growth of the member whose party slot they were swapped into.
Start: practice save "029 Lands End Star.srm", booted (smrpg-glitch-fuzzer/states/JP_029.st or US_029.st). No memory is written.
Format: buttons:frames, "-" means nothing held. L R U D are the d-pad.

JP 1.0: D:32 DL:16 D:16 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:16 UR:16 R:56 UR:8 R:8 UR:8 U:16 UR:8 U:8 UR:8 R:40 UR:8 R:8 UR:16 DR:8 UR:8 R:8 UR:8 R:8 UR:16 R:16 UR:16 R:8 UR:8 R:8 UR:8 R:8 UR:8 R:8

US: identical to JP

Then idle until the star ends, and tap A (2 frames on, 28 off) through the level-up screens, default bonus.
Expect Peach 11 to 12. Swapped: attack +4, defense +3, magic attack +5, magic defense +3, max HP +11 (7 + bonus 4).
Without the swap: +3, +3, +4, +3, max HP +11 (6 + bonus 5). Both match the ROM level 12 rows for Mallow and Peach (file offset $3A1B39, same on JP and US).

## Start delays (rechecked separately, 2026-12-24)
The list above works after idling 0, 3, 11 or 18 frames first. After 7 it is one kill short, so Peach does not level. After 20 or 37 an enemy reaches Mario before the box.
The earlier runs at 7, 20 and 37 used their own walking inputs, given here. Each list already includes its starting idle; do not add another.

JP delay 7: -:7 D:32 DL:16 D:16 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:16 UR:16 R:56 UR:8 R:8 UR:8 U:16 UR:8 U:8 UR:8 R:40 UR:8 R:8 UR:16 DR:8 UR:8 R:8 UR:8 R:8 UR:16 R:16 UR:16 R:8 UR:8 R:8 UR:8 R:8 UR:16 RB:3 R:5 DR:8 UR:8 DR:8 UR:8

JP delay 20: -:20 D:32 DL:24 D:8 DR:8 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:8 UR:16 R:40 URB:3 UR:13 R:8 UR:24 U:8 UR:16 R:40 UR:8 R:8 UR:16 DR:8 URB:3 UR:13 R:8 UR:16 R:8 UR:8 R:8 UR:8 R:8 UR:8 R:8 UR:16 R:8 UR:16

JP delay 37: -:37 D:32 DL:24 D:2 DL:2 D:10 R:8 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:16 U:16 R:56 DR:16 UR:8 U:8 UR:16 U:8 UR:8 U:8 R:48 UR:8 R:8 UR:8 DR:8 RB:3 R:5 UR:32 RB:3 R:5 DR:8 UR:48 R:8 UR:16 R:8

US delay 7: -:7 D:32 DL:16 D:16 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:16 UR:16 R:56 UR:8 R:8 UR:8 U:16 UR:8 U:8 UR:8 R:40 UR:8 R:8 UR:16 DR:8 UR:8 R:8 UR:8 R:8 UR:16 R:16 UR:16 R:8 UR:8 R:8 UR:8 R:8 UR:16 RB:3 R:5 DR:8 UR:8 DR:8 UR:8

US delay 37: -:37 D:32 DL:24 D:2 DL:2 D:10 R:8 -:10 B:1 X:2 -:130 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 D:2 -:14 A:2 -:60 A:2 -:30 R:2 -:20 D:2 -:20 A:2 -:60 B:2 -:70 B:2 -:70 R:16 U:16 R:56 DR:16 UR:8 U:8 UR:16 U:8 UR:8 U:8 R:48 UR:8 R:8 UR:8 DR:8 RB:3 R:5 UR:32 RB:3 R:5 DR:8 UR:48 R:8 UR:16 R:8

No-swap controls in the recheck (no menu, same menu timing, swap then swap back) all gave attack +3, magic attack +4.
By hand: nobody has tried these exact lists by hand. The trick itself is in the 2021 Any% route for human runners.
