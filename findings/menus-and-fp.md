# Menus, FP and special moves

## Page 2 FP cost in battle (Dec 24 2026). Headless Snes9x, JP 1.0 + US. From the FP tests. Files: fp-battle-2026-12-24
- FORCED (JP 1.0 + US, one run each): with 7+ moves, a page 2 move in battle is charged the FP of the page 1 move in the same row, with no stop at 0. Save 013, Mallow with Poison Gas first and Shocker 7th: 20 FP -> 10 (shown cost 8), 8 FP -> 254, and 254 is kept after the fight. Control with Shocker 6th on page 1: 20 -> 12 (JP). The wrong charge is KNOWN (2021 route notes); the wrap was not found in the places searched.
  254 FP: every special refused in battle until FP is 127 + cost or less; menu HP Rain works (254 -> 252 -> 250 -> 248); Honey Syrup makes it 8; a Flower Jar refills it to the new max; a level-up leaves it. Lowest level by the learn table: Mallow at 12. Inputs and scripts: fp-battle-2026-12-24.

## 7th move cast from the pause menu (Dec 24 2026). Headless Snes9x, JP 1.0 + US. All FORCED (moves, HP and FP edited). Files: menu-7th-move-2026-12-24
- DEAD (FORCED tests, JP 1.0 + US): using the 7th-move menu cast for a stat gain or memory corruption. State 052nearA, Peach's 7th move set to each id 6-26 in turn, cast on Geno at 100 HP: only FP and HP changed in 7F:F800-FBFF, party and $7040-$709F.
  HP stops at 0 (Shocker at HP 1, 30, 100). Status from Poison Gas, Terrorize, Mute and Sleepy Time is lost when the menu closes. Other memory was only partly compared, and some low-memory differences were not traced.
- FORCED oddity, no use found: the cast can leave members at 0 HP in the field. They start the next fight standing and able to act, but the first enemy hit knocks them out, same as at 1 HP. All three at 0 HP lost that fight as normal.
  Not tested: Mario's moves (ids 0-5), a room change at 0 HP, winning a fight at 0 HP, targets other than Geno (except Shocker), a buttons-only repeat. Inputs: NOTES.md in the folder above.
