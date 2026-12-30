# Fake party member. Dec 25 2026. Headless Snes9x, JP 1.0 + US
Answer: yes to both. With number 6 in the party list, an inn copies gear, and one won fight takes Mario from level 5 to 15. Buttons only once the reset save is loaded. Both survive save + power cycle + load.

## How sure is each part
- The start card was rebuilt, not made by a reset in this run. 015 and 016 were saved at the Moleville block with buttons, then joined at byte 427. The working cuts came out as 40B-443 (57), the same as the real reset runs. Nothing after that was edited.
- Not yet run in one piece: power on, real reset, both swaps, inn, fight. So this is not REAL yet. It also needs a separate check.
- The reset stays TOOL-ONLY (1 in 117 at best, about 1 in 200 to 700 with human timing, calculated).

## Inputs after loading the card (Mario, Mallow, Geno, Swap command; $3041 is already 06)
1. X, Swap, Down, A, Right, Down x171 (row 172), A, B, B. Party 00 04 00: a second Mario in the last slot, gear in slots 21-30.
2. X, Swap, A (middle member), Right, Down x11 (row 11), A, B, B. Party 00 06 00. No stat or bag byte changed.
3. Inn: talk to the innkeeper, sleep. Gear 22-25: 06 04 07 0B > 07 0B 07 0B.
4. Fight: leave town, world map one stop left (room 064), touch an enemy, win. Leave 8 or more frames between menu presses.

## The fight (JP + US)
| | Mario before | after one win worth 8 EXP |
|---|---|---|
| Level | 5 | 15 |
| EXP | 130 | 2,194 |
| Max HP | 40 | 137-141 (depends on the bonus picked) |
| Attack / defense | 34 / 11 | 81-82 / 47-48 |
Why: the EXP code finds a member's data through a table with no limit (C2:DD84 US, C2:DD77 JP). Entry 6 is 01, so the EXP is added one byte off, to Mario's EXP HIGH byte. 8 EXP counts as 2,048. The second Mario then triggers the level ups.
**Hang to avoid:** the game reads Mario's current HP as number 6's level. If the last-slot Mario finishes the fight on a "bad" HP value, number 6 levels up and the bonus screen never ends (seen with 12 HP). Safe values for weapon 08 and 8 EXP, from the ROM table: 15-30, 38, 44, 45. Runs that finished on 18 and 20 got back to the field.
Side effects: Mallow and Geno are gone from the party, items 1-10 are overwritten, Peach's level and HP bytes get junk (she has not joined yet; effect unknown).

## Forced checks with controls (JP + US, party list poked)
- Inn, list 00 N 00. N=4 (control): only the heal and the 10 coins. N=5: gear 4-5 copied over 2-3. N=6: gear 24-25 over 22-23. N=7: items 14-15 over 12-13.
- Fight worth 9 EXP, 200 HP poked in every run. Control N=4: EXP +18, no level. N=5: gear 11-12 became 08 00 (EXP minus 1), so the fight picks the item number. N=6: level 5 to 16.
- N=7 fight: the prediction (weapon number + EXP) was WRONG. Nothing was written. Armor 2B makes the 2-byte value 11,016, over the 9,999 cap. Armor numbers up to 26 (hex) not tried.
- N=103, inn: 7E:000C-000F went from 5C A2 02 C0 to 5C C0 00 C0 as predicted, then black screen, room 000, CPU waiting at 7F:F760. A freeze, no control.

## Not tested
The one-piece run with a real reset, an accurate core for this chain, console, a second fight (by the code about 2,000 more EXP each, cap 9,999), number 5 or 7 with buttons only, Peach joining afterwards.

## Log entries
- Buttons only from a rebuilt reset card, TOOL-ONLY because of the reset (JP 1.0 + US): fake member number 6 (spot 14 = $3041). One 8 EXP fight takes Mario from level 5 to 15; an inn copies gear 24-25 over 22-23. Survives save + reload.
  Card: 015 over 016 cut at 427. Swap lowest member Down x171, then middle member Down x11, then inn or a room 064 fight finished on 15-30 HP. Not REAL yet: needs one run with the real reset and a disproof. Files: glitch-research/fake-member-2026-12-25/result.
- FORCED (JP + US): number 5 plus a won fight writes EXP minus 1 into gear slot 11 (9 EXP gave 08). Number 7 plus an inn copies items 14-15 over 12-13.
  Number 7 plus a fight wrote nothing with armor 2B (over the 9,999 cap).
- DEAD for code control (FORCED, JP + US): number 103 plus an inn changes the interrupt jump at 7E:000C to C0:00C0. Black screen, CPU stuck at 7F:F760.
  Swap spot 14 could give 103 after a fight of about 7 min 20 s (calculated), so it is a crash only.
