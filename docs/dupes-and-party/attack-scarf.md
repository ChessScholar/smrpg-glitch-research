# Attack Scarf on Bowser (JP 1.0)

Answers: does it work on others, with which inputs. [Picture](../../images/bowser_with_attack_scarf.png).

- REAL, TOOL-ONLY (Snes9x, 3 of 3 from power-on with one real Reset; the start file came from an earlier real Reset). **No disproof run yet, it is due.** Survived a save and load once.
- Needs Swap and a party of 3. Swap spot 142 with spot 0, go to the world map and back into Moleville (06C), do the same swap again. Bowser gets Mario's level, stats, moves and gear, scarf included. Mario keeps his.
- Inputs for each swap: X, Swap, Right, Down x141, Left, A, Right, Down x112, A, B, B.
- Start: `smrpg-calculator` hit_1.bin with 12 items thrown away in slot 1, preset 031 with the scarf on Mario saved over it, Reset at a cut from CD to 3C0 (about 2 ms).
- FORCED fight: Bowser's damage 40 to 70 with it.
- NOT FOUND for Geno, Mallow, Peach. DEAD (code, the bounce tested once): through the Equip menu (the scarf is taken off in the frame it lands), one cut save alone, a second Mario, Game Over, scripts. Wearing it is not checked on load or in fights (FORCED, Geno and Bowser). Reopen if anything else writes 7F:F822, F836, F84A or F85E.

Files: `smrpg-hunt-scarf` (NOTES.md, run/py/full.py).
