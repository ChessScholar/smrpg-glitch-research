# Save corruption calculator (JP 1.0)
Source: src/page.html + src/core.js, built by `PYTHONIOENCODING=utf-8 python py/build.py` into web/index.html.

## What counts
- Bytes 0CF-3BF are FF in all 55 presets. A Reset that lands before 3C0 depends only on 000-0CE: characters, gear, items, key items, coins, FP, frog coins, name, counters.
- Not on any menu: BD/BE Jump uses (2 uses = 1), BF Mystery Egg / Lamb's Lure, C0 Super Jump record, C1 Lucky Jewel, C8-CC leftovers of enemy magic and special attacks, CD/CE mine cart record.
- C8-CC: 47 fights with A only (Snes9x), C8 changed in 7 (presets 005 x3, 010, 029, 032, 033). Shopping, walking, saving: no change.
- Throwing an item on the Trash can (id A0, last line of the 2nd item page): total +255 minus the item id, coins unchanged. A on the item, Right (twice for items usable in the field), down, A. Tested on 14 items.

## Checks
- Page against a direct sum in Python: all 2970 ordered pairs of the 55 presets and 6 known setups, 0 differences (py/truth.py).
- 49965 suggested trades, 817 coin totals, 1161 names: sums fit.
- Typing every visible number of presets 000-023 into a New Game file gives the same total (hidden numbers aside); 024 on are off by 1, 040 on by 9, because Peach knows another character's special there.
- Real Reset, BizHawk 2.11.1, SubBSNESv115+: old = preset 014, new = preset 012 after a shopping trip (392 coins, 7 Punch Gloves), trade from the page: sell 6 Punch Gloves + Work Pants, throw 1 Able Juice, 511 coins. Trade in Snes9x with buttons, Reset in BizHawk on the 2nd frame after A. Reset Instruction 9000-9100 old file, 9120-9280 empty, 9300-10060 loads, 10080-11140 empty, 11160 on new file (steps of 20). 3 of 3 loaded (9400, 9700, 10000): LV 4, 3 stars, Moleville Mines, 511 coins. Stopping points B1-3C0, the same as the page. All from one saved moment; no console.
- Files: trade/out/newpair.srm (slot 1 old, 2 new, 3 spare), trade/scripts/tr2.py, tr3.py, dbg3.py, tr9.py, bz/np1-3.lua.

## Changes
- Dec 26: "Reset page to default" button with Undo (src/page.before-default-button.html is the version before).
- Dec 26: page opens with the name あ in both saves (his slot name), one-tap button to switch to the preset name しくく. あ is 112, 210 less than しくく over the 8 letters. Lists and examples keep the real preset name.
- Dec 26: searchable list "How the game counts everything" (165 bag entries, 27 specials, 164 letters, two empty places). An item counts as its item number, an empty place 255, a blank letter 32, a special 1 to 128. HP, max HP, EXP, coins, Frog Coins and the mine cart record count as (number mod 256) + (number / 256). Checked: totals of all 55 presets rebuilt from the list match the raw saves; names match the ROM (py/truth2.py). Fixed: Super Jump record is one byte (C0), C1 is the Lucky Jewel counter; Goodie Bag is an item, not a key item (game code C0:C555: price 0 = key item).
- Dec 26: "Which save is which" at the top of the page: old save, new save and final file in plain words, filled with the two saves typed in. For the short stretch (Reset after 3C2) it says that place and party come from the new save. Checked with all 7 examples and the 2,970 pairs again.
