# Results that worked once or are unfinished (JP 1.0)

Answers: which leads already worked at least once, what exactly was done, what is missing. Read before calling an idea untested.

## 1. Two Resets in a row, 015 over 016 (Dec 25, one full run from power-on)
**Status: worked once. TOOL-ONLY so far. Not 3 in a row, no disproof run, no console.** Buttons and two Resets, no memory edits. Swap opened with Mario, Mallow, Geno, and the memory trick worked.

**Why it works:** a failed total only changes byte 0. So the first Reset only has to land between the party size (3C2) and the Swap flag (452), with no fitting total and no box height. A second save, with a shop trade, fixes the total.

| | Stopping points | Time after the game reads A | Best odds, perfect gap | By hand (calculated) |
|---|---|---|---|---|
| First Reset, slot in use | 144 (015: 10066-10209; 012: 10077-10220) | 28.85-29.22 ms, 0.37 ms wide | 1 in 45 | 1 in 75 to 140 |
| Second Reset, slot empty | 804 (8140-8940), cuts B1 to about 3CF | 25.5-27.6 ms, 2.07 ms wide | 1 in 8 | 1 in 14 to 26 |
(These times count from the game's pad read. The by-hand walkthrough scale starts 0.4 ms earlier: add 0.4 to compare.)

| Run | Pair | First Reset | Total off by | Trade in Moleville | Second Reset | Result |
|---|---|---|---|---|---|---|
| a | 015 over 016, plain | 10150, wait 23 (3D4 = BA) | +159 | buy Cymbals (0A), sell 05, sell 63 (823, 781, 816, 821 coins) | 8500, wait 5 | hit, 3 members, Swap opens |
| r1 | 012 over 016 (016 with three 09 bought) | 10079, wait 0 (3D4 = 55) | -793 | buy 09, 0A, 0A, 61 (644, 594, 552, 510, 490 coins) | 8160, wait 11 | hit (run twice). Its 4th party place held Bowser |
| r2 | same as r1 | 10150, wait 17 (3D4 = AB) | -2,923 | none with 6 steps or fewer | not run | landed right, not repairable |
| r3 | same as r1 | 10218, wait 38 (3D4 = 92) | -1,605 | none | not run | landed right, not repairable |
A first try at 10060 landed 24 bytes early. The repair then gave a normal file with Bowser.

**Useful details**
- The camera broke r2 and r3. Load and hop at once keeps the preset's camera (015: C0FB/E0FF, 016: C0FB/F8FF). Leaving the inn and coming back first gives 00FC/1000 and moves the total by about 2,600, more than a trade can fix. So: use plain 016 and make the first save straight after loading, no walk.
- 015 over plain 016: every first landing can be fixed with at most 4 trade steps (calculated). 012 over plain 016: only 65% with up to 5 steps. 011 over 016: 35%.
- Too early on the first Reset costs nothing, try again. Too late (past 452) needs 016 put back. A second Reset that is a little late (up to 452) keeps party and flag and only needs a new trade.
- Moleville shop ids: 08, 09, 0A, 29, 2C, 2A, 2B, 61, 64.

**What stops it by hand**
- Someone must know how far the total is off. Run a and r1 read the save file between the Resets. A flash cart allows that, an original cartridge needs a reader.
- 015 and 016 both show LV 5 and 3 stars, so "nothing happened" and "too late" look the same. 012 over 016 fixes that (hit = LV 4 with 3 stars once repaired) but is often not repairable.
- Two estimates disagree. First estimate: the odds above, with the file read in between. Later estimate: blind, the first Reset can leave 9 to 14 different totals, "roughly 10 times worse odds than one Reset".
- A miss costs a full walk to the shop.

**What would settle it:** the save file can be read off the card between tries; or the first save's box height and camera made repeatable, so few totals remain; or something on screen that shows the first landing.
Working folder: `save-reset-2026-12-24/two-resets-2026-12-25` (NOTES.md, scripts, logs, start card).

## 2. Tower route: Bowser joins twice, then is swapped out (preset 015 only)
**Status: both Resets and the party of 6 have worked in 4 full runs (the "two Marios" work, disproof held). Getting rid of every Bowser: one full run.** Ends with 6 members, so **the endless cursor does not work.**
- First Reset, after-Bowser save over before-Bowser save: 330 stopping points (453-59C), 0.85 ms, 29.62-30.46 ms after A. Second: 469 (3C8-59C), 1.2 ms, 29.26-30.46 ms.
- Measured with random Resets, 10 ms spread, same jump luck for all: 1 in 95 and 1 in 64, together about 159 tries, against 1 in 207 for 015 alone. Time by hand about the same: 125 against 130 minutes (estimate, 10 ms spread, 7 s).
- A hit and "too late" look the same until Booster Tower: **door closed = hit, open = too late.**
- Steps: `../by-hand/dropped-setups.md`. Side use, a second Mario: `../dupes-and-party/two-marios.md`.

## 3. 015 over 016, versions A and B: one hit each
Dropped because 015 alone has the same window. Steps: `../by-hand/dropped-setups.md`.

## 4. Fake member (number 6 in the party list), from the 015 over 016 file
A won fight worth 8 EXP takes Mario from level 5 to 15. Checked by a separate check: held ONCE in one piece from a real Reset (level 5 to 14 to 18 with two 6 EXP fights), not 3 in a row.
- Hang to avoid: the last-slot Mario's HP after the fight. **Safe: 15 to 30, or 38.** Full health (40), 1-14, 31-37, 39 and a knockout hang. (Older notes also list 44 and 45.)
- 171 Downs give a wrong member about 1 time in 15 ($30E2 is 87 instead of 00). Save first, wait a few frames, try again.
- Cost: Mallow and Geno leave, items 1-10 are overwritten. Inputs: FAKE_MEMBER_RESULT.md in the project files.

## 5. Ending from Tadpole Pond with the Swap screen
3 of 3 from a rebuilt card, disproof from a real Reset PAUSED with no result. Steps: `routes-after-a-hit.md`.

## 6. Factory walk from the Rose Town version of 009 over 015
One run in Snes9x. The Reset step itself is 3 of 3.

