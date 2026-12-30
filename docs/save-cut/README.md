# Getting Swap by cutting a save (JP 1.0)

> **Correction, Dec 26 2026.** 012 over 016 has only 48 good Reset moments on the real saves, not 125: about 1 in 252 to 294 by hand, not 1 in 87. The 125s for 013, 014 and 015 over 016 are wrong for the same reason, read from the practice saves only ([why](pair-search.md)). The best setup for a person is 015 alone: 1 in 99 to 122 with ONE timed B press and the old saves at the lowest box height, or 93 tries on average if the save file can be read in between ([steps](../by-hand/README.md)).



## Goal
**The main goal of the project.**
A setup a person can do on console that opens the Swap screen (いれかえ, last line of the top right box in the X menu) with 3 or fewer members and no Bowser, better than 1 in 100 tries. Saves from after Bowser joined are allowed. A hit that only mixes or repeats progress does not count.

## How it works in three sentences
Pressing Reset during a save leaves the new save in front of the cut and the old save behind it. If the cut lands after the party (bytes 3C2-3C7) and before the Swap flag (byte 452), the file has the new party and the old save's Swap flag. The game loads it only if the total of all bytes still fits.

## Best results
| Result | Label |
|---|---|
| **By hand:** preset 015 alone, 0.32 ms window, 1 in 187 to 350 measured with human-like timing | REAL, TOOL-ONLY so far. No console hit, no disproof run. Steps: `../by-hand/steps-015-alone.md` |
| With equal box heights it is 1 in 99, without 1 in 690 (40 hits in 7,495 tries). Heights matched in 45% of tries | measured |
| **Earliest:** Mario alone, level 1, preset 001 over a never-used slot, one exact instruction. Reaches Smithy's Factory | REAL, TOOL-ONLY. The Swap part held a disproof check; the walk to the Factory has not had one |
| **No Bowser file needed:** 009 over 015, Bowser joins 3rd, Factory reached | REAL, TOOL-ONLY, held a disproof check on the full route |
| **Two Resets in a row,** 015 over 016, no jump timing: 0.37 ms, then 2.07 ms | worked ONCE from power-on, see `worked-once.md` |

## The limits
- One Reset, among the saves searched so far: at most 125 stopping points, 0.32 ms (`ruled-out.md`, first table).
- A first Reset that ignores the total: at most 144 stopping points, 0.37 ms.

## Leads, best first
1. **One Reset with the same box height every time** (byte 3D4). Measured 1 in 99 when heights matched. What is needed is a way to hit the box at the same height on every try: `../camera-and-box/box-height.md`. The practical workaround is to prepare the old saves ahead of time at the lowest height (45), so that only one jump has to be right. **Measured with real Resets in BizHawk: 52 hits in 5,764 tries, 1 in 111** (015 alone, one aimed B press, human-like random timing).
2. **Two Resets, 015 over 016, with the save file read in between.** First about 1 in 76, second about 1 in 14 (calculated); height, camera and total don't have to match. One rehearsal round worked in the emulator (45 + 10 tries). It needs the save file to be copied off the cartridge between the two Resets, so a flash cart. `worked-once.md`.
3. Bowser joining a party of 2 (009 over 015 does this, 9 stopping points). No wider pair without a big trade: 009 over 016 has 113 points but needs about 10 trades.
**Pair search:** 1,150 Swap pairs among the 55 presets and 16 earlier saves were ranked by calculation, and none beats 125 points, 0.32 ms (`pair-search.md`). That only covers saves that already existed. Saves made on purpose, with an extra fight, flag, item or level, were not searched.

## Files
| File | Answers |
|---|---|
| `how-a-cut-works.md` | How the save is written, what each save byte is, what file select shows |
| `pair-search.md` | The ranked list of all preset pairs with trades, and how to use the lookup tool |
| `pairs-and-windows.md` | Every pair of saves tried or calculated for Swap: window, inputs, label, disproof |
| `worked-once.md` | Results that ran once or are unfinished, with what is missing |
| `ruled-out.md` | What is ruled out, why, and what would reopen it |
| `swap-cursor.md` | What the endless Swap cursor can change |
| `routes-after-a-hit.md` | Factory and ending with a Swap file, press by press |
| `../by-hand/` | Step lists, timing, record of tries on a real console |
