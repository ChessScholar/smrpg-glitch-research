# Disproof check: swap screen opens Bowser's Keep and Smithy's Factory (Dec 25 2026)

**The claim held on JP 1.0. It could not be broken.** 3 of 3 whole chains in a row from power-on, in BizHawk's bsnes core (SubBSNESv115+), with the real mid-save reset. No save states, no memory writes in those runs.
US gave the same result, 3 of 3. Those runs were done before the project went JP only, so the US control was skipped.

Private copy `smrpg-hunt-flowercheck`, own save folder, 1 emulator, start card read from a file at power-on.
Card: the presets 016, 015, 016 in slots 1, 2, 3, byte for byte. 016 has Bowser in the party.

## Runs
| Run | Reset at instruction | Hold / gap in frames | End |
|---|---|---|---|
| JP 1 | 10140 | 2 / 8 | room 15E, Factory |
| JP 2 | 10166 | 3 / 9 | room 15E, Factory |
| JP 3 | 10193 | 4 / 11 | room 15E, Factory |
| JP control, no swaps | 10150 | 2 / 8 | room 00F, map stop 3 |
| US 1, 2, 3 | 9834, 9861, 9887 | same three | room 15E, Factory |

- Same steps as the claim: Down x224 and Up x55, then Down x58 and Up x52. The cursor rows matched it (224, 169, 227, 175) in all six runs.
- The reset window on JP was 57 instructions, 10138-10194 here (10148-10204 in the older notes, so it moves a little with the inputs). Each run used a different point in it.
- The waits before the two saves were 8 and 27 frames every time (US 8 and 29). The emulator repeats exactly, so those waits were tried only once each.
- Control: the script then tried every button from every map stop it could reach. 21 stops: 2 3 7-20 22-26. Bowser's Keep (4) and the Factory (5) were not among them. That search used save states.

## Real reset card against the rebuilt one
17 data bytes differ, plus the 2 checksum bytes. All three JP reset cards were identical to each other.
- 3D4: depends on the frame Mario touches the save block.
- 3D8 to 3E7: 16 position-like bytes. They look like camera or scroll values, not proven.
- None of them touches party, items, story flags or the swap bit. Both cards lead to the same place, so the differences don't matter for this trick.

## Story flags against the claim's list
All the listed ones were set, and the control set none of them: 7070.5, .6, .7; 7071.0-2; 704B.7 to 704C.4; 7074.4 to 7075.1.
**Missing from the list:**
- **7060.4.** Set by Rose Town's own entry script (event 556), which takes another branch after the swaps. The control does not set it. Event 556 skips a scene there once it is on.
- **708F.2**, set by the Factory's first room (event 2399), and **709A.3**, set at the Keep (event 2234). Those are the normal arrival flags.
- 7043.7, a temporary bit, gone again by the Keep.
What the listed ones can touch (code): 704C.0-4 are tested by the Marrymore inn and chapel scripts, so Marrymore may behave oddly if visited later. No script tests 7070.6, 7071.0-2 or 7074.4 to 7075.1.
Script variables 70A0 and up also changed. They are counters and map positions, most of them in the control too.

## Not checked
- Saving after the skip and loading again (the claim says it works).
- Whether the Factory can be finished.
- A console or a person. The reset window is 142 microseconds, so TOOL-ONLY.
- How the two presets were first made. 016 must come from after Bowser joins, so this is not a skip in one fresh playthrough.
