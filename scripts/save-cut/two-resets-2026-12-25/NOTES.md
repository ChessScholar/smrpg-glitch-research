# Swap with no Bowser in the party: two Resets in a row, and a ranking of one-Reset pairs (JP 1.0, Dec 25 2026)

BizHawk SubBSNESv115+, private copy `smrpg-hunt-flowercheck`, 1 emulator. US not tested. No console test.

## The idea
A Reset during a save fails the checksum almost everywhere, and the slot shows empty. But the boot check only changes byte 0 to FF. The other bytes stay, and the next save writes over them from low to high (both tested). So the job splits in two:
1. **First Reset:** only has to land between the party size (byte 3C2) and the Swap flag (byte 452). No checksum, no matching jump height, no trade.
2. **Read the card,** and work out how much the sum is off. A shop trade in the new save makes up exactly that amount.
3. **Second Reset:** save the traded file over the "empty" slot. Any cut from the coins (B1) to about 3CF passes.

## Measured windows
| | Cuts | Time | After the game reads A | Best odds per try |
|---|---|---|---|---|
| First Reset, slot in use (question asked) | 144 (015: instructions 10066-10209, 012: 10077-10220) | 0.37 ms | 28.85 to 29.22 ms | 1 in 45 |
| Second Reset, slot empty (no question) | 804 (8140-8940) | 2.07 ms | 25.5 to 27.6 ms | 1 in 8 |

- Best odds = window / 16.64 ms, for a steady gap between A and Reset. With a person's spread, scaled from the figures in JP_CONSOLE_WALKTHROUGH.md: about 1 in 75 to 140, then 1 in 14 to 26. Calculated.
- The times count from the game's read of $4218. That walkthrough's scale starts 0.4 ms earlier, so add 0.4 to compare. One byte takes 2.58 us (measured with write hooks).
- The empty slot saves 1.3 ms earlier than a slot in use.
- Early first tries are harmless: 016's bytes after the cut are still there, so try again without restoring. A late one (past byte 452) needs 016 put back.
- A second Reset that is a little late (up to byte 452) keeps the party and the flag. It only needs a new trade.

## Runs from power-on (buttons and two Resets, no save states, no memory writes)
| Run | Pair | First Reset | Trade | Second Reset | Result |
|---|---|---|---|---|---|
| a | 015 over 016, plain presets | 10150 | +159: buy Cymbals (0A), sell 05 and 63 | 8500 | loads, walks, 3 members, Swap opens, cursor row 173 writes 19 08 20 08 ... |
| r1 | 012 over 016 (three 09 bought) | 10079 | -793: buy 09, 0A, 0A, 61 | 8160 | same (run twice, with two cards) |
| r2, r3 | same as r1 | 10150, 10218 | -2923 and -1605, no trade of 6 steps or fewer | not run | first Reset landed right, not repairable |

So it works, but **not yet 3 in a row on one pair**. A first try at 10060 landed 24 bytes early. The repair then gave a normal file with Bowser.

## Camera bytes (3D8-3E7), what broke r2 and r3
- Load and hop at once: they stay as in the preset. 015: C0FB / E0FF. 016: C0FB / F8FF.
- Leave the inn and come back first: 00FC / 1000. That moves the sum by about 2600, more than a trade can fix.
- The jump wait does not change them. It changes 3D4 (height) and 40A (0 or 1).
- 016 after a shop trip and a fresh load still had 10FC / 1000. Likely because Mario was saved at 49,118 and not 48,117. Not checked further.
- So: use plain 016 and make the first save straight after loading, with no walk.

## Which pair for a person
- **015 over plain 016:** every landing spot can be fixed with at most 4 trade steps (calculated). Problem: both files show LV 5 and 3 stars, so "nothing happened" and "too late" look the same.
- **012 over 016:** untouched LV 5 / 3 stars, too late LV 4 / 2 stars, hit LV 4 / 3 stars. But with plain 016, trades of up to 5 steps fix only 65% of landings (calculated). Next step: a longer trade, or a trade in 016 that ends on the exact spot 48,117.
- 011 over 016: 35%.
- A person has to read the card between the two Resets. A flash cart can do that, an original cartridge can't without a reader.
- Moleville shop rows: 08, 09, 0A, 29, 2C, 2A, 2B, 61, 64 (ROM 3A402F).

## One Reset: every preset pair, Swap with no Bowser in the party (`rank.py`, `one.py`)
Odds = window x chance that the height byte fits. Two random jumps fit 1 time in 31. Camera bytes taken as "load and hop".

| Pair | Window | Height | About |
|---|---|---|---|
| 015 over 016, cuts 40B-443 | 0.147 ms | must fit | 1 in 3,500 by chance, 1 in 340 if the height fits 1 time in 3 |
| 001 over 020 (Mario alone, Mushroom Kingdom inn spot) | 0.034 ms | free | 1 in 500, but the sum is off by 4328 |
| 015, 012 or 011 over 016, cuts before 3D4 | 0.023 ms | free | 1 in 720 |
| 015 over 017 | 0.121 ms | must fit | 1 in 4,200 |
| 015 over 018 | 0.080 ms | must fit | 1 in 6,400 |
| 014 over 016 or 017 | 0.05-0.06 ms | must fit | 1 in 9,000 or worse |

"1 time in 3" is the figure from the Reset test for tapping B while the file loads. It was not tested here.
**No other preset pair reaches 0.14 ms with one Reset.** Hard limit for any pair: 144 cuts, 0.37 ms. Two Resets reach that limit without the jump. Pairs made by playing on from a preset were only looked at for 015 over 016, where the leftover script bytes 401-405 are what splits the window.

## In short (as written for the log)
- Works, TOOL-ONLY for now, JP 1.0, needs a 3 in a row and a disproof: Swap with no Bowser in the party through two Resets. 015 over 016, first Reset anywhere in 144 cuts (0.37 ms, no height match), then a shop trade and a second Reset in 804 cuts (2.07 ms) over the erased slot. One full run from power-on (10150, then 8500). Folder: save-reset-2026-12-24/two-resets-2026-12-25.
- One Reset: not found in the 55 presets, any pair other than 015 over 016 with 0.14 ms or more for Swap with no Bowser. Next best 015 over 017 with 0.12 ms. Paper only (rank.py).

## Rerun
`kt.sh id wait1 n1 wait2 n2` in the private folder, with card and trade file set in `kt.sh` and `two.lua` (015: `two_016_015_016.bin` + `trades.lua`; 012: `two_ready.bin` + `trades012.lua`). `need()` in `two.lua` works out the missing sum from the card.
