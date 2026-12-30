# Pair search for Swap (いれかえ) without Bowser, one Reset, JP 1.0

> **Correction, Dec 26 2026.** The 125 for 012, 013, 014 and 015 over 016 is wrong for real saves. The search treated bytes 3F0-436 as equal when both files use the same box, but they hold story and script values: 3FE changes between 012 and 013, 3F6 and 41E-424 between 014 and 015, 401-405 between 015 and 016. Checked on real saves for 012 over 016 (48 stopping points, 7 hits in 1,723 random tries); for 013, 014 and 015 only read from the practice saves. It would reopen if both files can be made to write the same values there.

Dec 26, 2026. Everything here is calculated from real saves. Nothing on this page was run in an emulator or on a console unless it says so.

## Result
- Searched: every new save over old save among the 55 presets plus 16 saves from earlier setups, every stopping point. 1,150 pairs can turn on Swap with 3 or fewer members and no Bowser.
- **Widest window found: 125 stopping points, 0.32 ms** (save bytes 3C7 to 443). No pair in this search beats it. The choice of pair only changes the trade, the walk and what a hit looks like.
- All of these need both saves made at the same save box, with the same walk and the same box height. If the height differs by 1, only 14 of the 125 points are left (0.04 ms).
- Calculated odds when everything repeats: 1 in 57, 87 or 161 at a hand spread of 5, 10 or 20 ms.

## Best pairs (new save over old save)
A hit always gives the new save's level, bag, coins and party, plus the old save's Swap command and stars, at the box where both were saved.

| | New over old | Trade | Coins new / old | Can file select show a hit? |
|---|---|---|---|---|
| 1 | 012 over 016 | In 016 throw away 1 Mid Mushroom (スーパーキノコ). No shop | 644 / 823 | Yes: LV 4 with 3 stars. 012 has 2 stars, 016 is LV 5 |
| 2 | 012 over 016 | In 012 buy 1 Pick Me Up (ふっかつドリンク, 5 coins, Rose Town). 016 untouched | 639 / 823 | Yes, same as 1 |
| 3 | 013 over 016 | In 013 buy 1 Fearless Pin (きょうふふせぎバッジ) and 2 Thick Pants (しっかりパンツ) | 486 / 823 | Partly: LV 5 with 3 stars and 013's bag; 013 itself has 2 stars |
| 4 | 015 over 016 | In 015 buy 1 Punch Glove (パンチグローブ, Moleville). In 016 buy 1 Mushroom (キノコ, Rose Town) | 787 / 819 | No: both are LV 5 with 3 stars |
| 5 | 014 over 016 | In 014 buy 1 Mushroom (Rose Town) and 1 Work Pants (ばっちいパンツ, Moleville) | 768 / 823 | No: both are LV 5 with 3 stars |

- Already known and still level with these: 015 alone at Mario's Pad (before Bowser over after Bowser), 125 points, no trade. Emulators only.
- Two members instead of three: 010 over 016 (Mario + Mallow), 7 purchases, 10 coins left. Mario + Mallow from 009 over 016 gets 113 points and needs about 10 trades.
- All five trades were rebuilt byte by byte and tested with the game's own total: 125 points each.
- Not covered: saves made on purpose with an extra fight, flag, item or level. Also not checked: that each preset can walk to the shop named. The shop list by story point is a guess from the route.

## Two Resets
- No number of Resets gets past 0.37 ms. The party (3C2 to 3C7) and the Swap flag (452) must come from different saves, so one Reset always has to land between them: 144 stopping points at most.
- **No pair lets the player see the first landing.** A first landing that loads and shows on file select is already the finished Swap file. Any other first landing shows as an empty slot.
- Without reading the save file it is worse than one Reset: the second Reset (756 points, 1.94 ms, about 1 in 14) would be spent on every first try, and a late one wipes the first landing.
- With the .srm copied off the flash cart between Resets it is better: first Reset 0.37 ms, about 1 in 76, and height, camera and total don't have to match. Then read the total, trade to fit it, and do the 1.94 ms Reset. Put the copied .srm back after a miss.

## The tool
Working folder: `smrpg-save-lookup` (python, uses all cores, reads copies of the presets only). Run from its `py` folder.

- `python build_table.py`: the full table, out/lookup.sqlite, 23 seconds. Table `cut` has one line per stretch: new, old, mode, c1, c2, points, off, room, party, swap, stars. `off` = how far the total is from loading, 0 loads.
- Mode A = saves as they are, B = same height and camera, C = both made at the same box by the same walk.
- `python swap.py`: ranks every Swap pair, out/swap_pairs.csv.
- `python swaptrades.py`: easiest trades for each pair, out/swap_trades.txt (item ids; names in data/game.json).
- `python verify.py`: rebuilds chosen pairs with their trades and counts the stopping points that load.
- Own saves: `load(['file.srm:1'])` in lib.py takes slot 1 of a card file.
- Also there, unfinished: data/flags_raw.json (568 story flags with what sets and checks them) and graph.py / reach.py (which rooms a file can reach). On hold.

Known results it found again: 015 alone, 015 over 016, 015 over 012 (769 points), 004 over 011 and 004 over 002 (756 points), Land's End from the split room number (1 point).
