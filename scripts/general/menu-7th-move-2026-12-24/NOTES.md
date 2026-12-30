# 7th move cast from the pause menu (Dec 24 2026). Headless Snes9x, JP 1.0 + US. Everything is FORCED (moves, HP, FP edited)

Log entry:
- DEAD (FORCED tests, JP 1.0 + US): using the 7th-move menu cast for a stat gain or memory corruption. State 052nearA, Peach's 7th move set to each id 6-26 in turn, cast on Geno at 100 HP: only FP and HP changed in 7F:F800-FBFF, party and $7040-$709F. HP stops at 0 (Shocker at HP 1, 30, 100). Status from Poison Gas, Terrorize, Mute and Sleepy Time is lost when the menu closes.
  FORCED oddity, no use found: the cast can leave members at 0 HP in the field. They start the next fight standing and able to act, but the first enemy hit knocks them out, same as at 1 HP. All three at 0 HP lost that fight as normal. Inputs and scripts: glitch-research/menu-7th-move-2026-12-24.

## Inputs
State: smrpg-glitch-fuzzer/states/JP_052nearA.st or US_052nearA.st (pause menu open, Equip opened and closed, so 7E:2A06 = 0).
Edits: FP 7F:F8B1 and F8B2 = 99; Peach's moves at 7E:FBA0 (4 bytes) = ids 0-5 plus the tested id; HP words at 7E:FA91 (Mario), FB11 (Geno), FB91 (Peach).
Presses (2 frames each, then the wait): Up 20, A 90, Down 20, Down 20, A 60, Up 20 (7th move), A 60, Up 20 (Geno), A 90 (cast), then B 60 until the menu closes.

## Notes
- The menu works on its own copy of the party (7E:FA80, FB00, FB80 for spots 1-3; HP at +11, max at +13, moves at +20, status at +40) and writes HP back when it closes. Edits to 7F:F800 while the menu is open are ignored, so a first sweep that edited moves there was thrown out: it had cast Shocker every time.
- Shocker did nothing to Mario or Peach with the gear in save 052, only to Geno.
- Come Back sets HP to half the maximum, so on a healthy member it lowers HP (100 -> 60 of 120).
- Moves that hit all three members: Group Hug, Psych Bomb, Terrorize, Poison Gas, Bowser Crush, Geno Blast, Geno Flash, Star Rain.
- Wider check: 7 non-healing moves against Therapy with the same presses. From 7E:1000 up, the differences were in 7E:01Fxx, F5xx-F8xx, FAxx-FBxx and the party's HP and FP. 7E:0000-0FFF, BW-RAM outside $7000-$71FF and most of I-RAM also differ, but were not traced. $7000-$71FF differed once ($700E, US, Terrorize), in a run where an enemy had just touched Mario.
- US: after Terrorize and Poison Gas Mario could not walk. That was the enemy beside him starting a normal fight.

## Not tested
Room change at 0 HP. Winning a fight at 0 HP. Targets other than Geno for moves besides Shocker. Buttons-only repeat, since nothing useful turned up.
