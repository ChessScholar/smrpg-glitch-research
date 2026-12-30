# Swap by hand from save 015 alone, reading the save file in between (JP 1.0, Dec 26 2026)

## Result
**There is a setup below 100 tries on average in the emulator at a normal hand spread (10 ms): 93 tries on average, measured in 70 whole rounds (6,490 tries, 70 hits; calculated 86).** It needs a flash cart whose save file can be read on the PC between Resets. You don't have to time the jump, just mash B.

- A hit gives: Mario, Mallow and Geno, no Bowser, いれかえ (Swap, last line of the top right box in the X menu) opens. Level, bag and coins are those of the new save (after a rescue, minus a small shop trade).
- Label: **REAL in the emulator, HUMAN by random timing. No console hit yet.**
- 3 whole rounds in a row from power-on, chosen beforehand, random Resets, nothing aimed: 3 of 3 (12, 9 and 66 tries). Each one opened Swap, saved, Reset, loaded and opened it again.
- Without reading the save file (one Reset, timed jump) it is about 1 in 100 at 10 ms: right on the line, not clearly below it.
- **012 over 016 is not the best pair.** The 125 stopping points in the notes don't exist on real saves; it has 48.

## The two ways
Both start from the same card: slot 2 = new save (before Bowser), slots 1, 3, 4 = old saves (after Bowser joined), all made at the Moleville inn with the same camera and the lowest box height (byte 3D4 = 45).

| | Way A: one Reset | Way B: read the file, rescue near misses |
|---|---|---|
| Jump | timed, 3 frames wide | mash B |
| Stopping points that help | 125 (0.32 ms), only at height 45 | all 144 (0.37 ms), any height |
| After a try | load the slot, press X, look | nothing. Every 3 tries read the file |
| Extra step | none | about half of the good landings (35 of 70) need one shop trade and a second Reset, 2.06 ms wide |

Why B works: a Reset that lands between the party and the Swap flag already has the right party and Swap. If the box height was different, only the total is wrong and the slot looks empty. The equal cameras keep the error small (mostly 1, 2, 4 or 6, now and then about -190), so a trade of 4 steps or fewer fixes it. The tool finds the trade for all of them.

## Odds
Random timing: the A press lands anywhere in a frame, A to Reset is a bell curve around 37.7 ms, waits and presses uneven. Real Resets in the middle of a frame. No aimed hits in this table.

**Way A, tries and hits (card_ON, slot 2 over 1, 3, 4)**
| A-to-Reset spread | jump spread | tries | hits | measured | calculated |
|---|---|---|---|---|---|
| 5 ms | 1 frame | 920 | 15 | 1 in 61 | 1 in 65 |
| 10 ms | 1 frame | 2,775 | 25 | 1 in 111 | 1 in 99 |
| 10 ms | 1.5 frames | 1,834 | 17 | 1 in 108 | 1 in 121 |
| 20 ms | 1 frame | 932 | 5 | 1 in 186 | 1 in 182 |

In all 6,461 tries the calculated byte and the real result agreed.

**Way B, whole rounds from power-on, B mashed (first and second Resets counted together)**
| A-to-Reset spread | rounds that reached the goal | tries in all | average per hit | half of the rounds within | calculated average |
|---|---|---|---|---|---|
| 5 ms | 30 of 30 | 1,721 | **57** | 44 | 56 |
| 10 ms | 70 of 70 | 6,490 | **93** | 50 | 86 |
| 20 ms | 20 of 20 | 2,823 | **141** | 126 | 158 |

- The 10 ms average is uncertain by about 12 tries either way, so the measurement alone can't rule out slightly more than 100. The calculation, whose timing model matched all 6,461 way A tries, says 86.
- Luck varies a lot: at 10 ms 46 of 70 rounds needed 100 tries or fewer, the longest took 430.
- The three official rounds (seeds 201 to 203) and 42 more used a first version that wasted about 9% of the good landings: 45 of 45 rounds, 4,792 tries, 106 on average. `read_save.py` now uses all 144. The first three rounds of the new version (601 to 603) also reached the goal, 3 of 3.
- With one timed jump instead of mashing, way B is calculated at 80 (10 ms, 1 frame), so timing the jump barely helps.

**012 over 016, all old saves at height 45, jump spread 1 frame**
| A-to-Reset spread | tries | hits | measured | calculated |
|---|---|---|---|---|
| 5 ms | 485 | 4 | 1 in 121 | 1 in 165 |
| 10 ms | 743 | 2 | 1 in 372 | 1 in 251 |
| 20 ms | 495 | 1 | 1 in 495 | 1 in 463 |

With this few hits the measured numbers are rough. The clear part: with equal heights every Reset at bytes 3C9 to 3EE was a hit (6 of 6), and every one from 3FA to 439 came up empty (11 of 11).

## Time
- One try, Reset to Reset: 1,311 frames = about 22 s (measured in the emulator, with Start mashed and uneven menu presses).
- Way B adds reading and putting back the file every 3 tries. a guess is 20 to 30 s with the FxPak Studio window open (not measured). About 30 s per try, so **about 45 minutes** at 10 ms, one rescue included.
- Way A: about 40 s per try with the look in the X menu and the repair (estimate), so about 70 minutes at 10 ms.

## Steps for a person (way B)
You need saves 015 (before Bowser) and 015 played on until Bowser joined, both saved at the Moleville inn: see [steps-015-alone.md](steps-015-alone.md).

Slots on file select: 1 top left, 2 top right, 3 bottom left, 4 bottom right.

### 0. The prepared card, once
From your own saves (823 coins in slot 2, 754 in slots 1, 3, 4; work on a copy):
1. Load slot 2. Walk out of the inn room and come back in.
2. Tap Up very briefly. Hold Left until Mario stops, then Up until he stops. Left and Up once more. He is in the corner next to the box.
3. Keep holding Up. Press B when the box starts to come down from its top. Save on the same slot. Up to はい (Yes, the upper choice), then A. Reset.
4. The same with slot 1.
5. Load slot 2, hold Up, don't walk. Press B once, about 0.1 s after Mario lands. Save on slot 2, Reset. The same with slot 1, saved on slot 1, then on slot 3, then on slot 4 (load slot 1 each time).
6. Copy the save file to the PC and run `python scripts/by-hand/swap-read-save-file/read_save.py yourfile.srm`. Slot 2 must show height 45 and slots 1, 3, 4 must show "stopping points 125 (good)". Make a save again if not. The camera must be 50fa/88ff in all four.
7. Keep this file. It is called START below.

### 1. One try
1. File select, slot 2 (top right), A. Hold **Up** right away and keep holding it.
2. When Mario stands on the floor, tap **B** again and again until the save menu opens. Let go of Up. The room must not scroll.
3. Go to the old slot: first try slot 1 (Left), second try slot 3 (Left, Down), third try slot 4 (Down). Press **A**.
4. It asks whether to erase the old data. Press **Up** to はい (Yes, the upper choice).
5. Press **A**, then **Reset about 38 ms later**, one quick "ba-dum". The good spot is 29.2 to 29.6 ms after the game reads A.
6. Mash Start to file select. Don't look at the slot, do the next try on the next old slot.

### 2. After three tries (slots 1, 3 and 4 used)
1. Stay on file select. In FxPak Studio, Save RAM library: make a checkpoint and export the .srm. Use only the save RAM part, not its save states.
2. Run `python scripts/by-hand/swap-read-save-file/read_save.py START.srm thatfile.srm`.

| It says | Do |
|---|---|
| too early / too late / empty, no use | put START back, three more tries |
| **HIT** | load that slot, press X. いれかえ (Swap) is the last line of the top right box, under ちず (Map). Save it on another slot |
| **NEAR MISS** | keep the file, go to part 3. Don't put START back |

### 3. The rescue
1. Load slot 2 and walk to the Moleville item shop. Don't touch an enemy, don't sleep, don't equip anything.
2. Do the trade the tool prints. In the shop's top left box, line 1 is かいもの (Buy), line 2 うる / アイテム (Sell items), line 3 うる / そうびひん (Sell equipment). The usual ones:

| Total off by | Buy | Sell | Coins from 829 | Coins from 823 |
|---|---|---|---|---|
| 1 | 2 パンチグローブ (Punch Glove, 1st) | 2 ふっかつドリンク (Pick Me Up) | 793, 757, 759, 761 | 787, 751, 753, 755 |
| 2 | 2 パンチグローブ (Punch Glove, 1st) | 1 ふっかつドリンク (Pick Me Up), 1 リフレッシュジュース (Able Juice) | 793, 757, 759, 761 | 787, 751, 753, 755 |
| 4 | 2 シンバル (Cymbals, 3rd) | 1 ハニーシロップ (Honey Syrup), 1 リフレッシュジュース (Able Juice) | 787, 745, 750, 752 | 781, 739, 744, 746 |
| 6 | 2 パンチグローブ (Punch Glove, 1st) | 1 リフレッシュジュース (Able Juice), 1 ツヨクナール (Energizer) | 793, 757, 759, 760 | 787, 751, 753, 754 |

3. Walk back to the inn room and save on **slot 2**. Any jump, any camera. Copy the file to the PC again: this is RESCUE.
4. The second Reset: load slot 2, hold Up, mash B, go to the near-miss slot (it looks empty). Press **A**, then **Reset about 35 ms later**. There is no question this time. The good spot is 25.9 to 28.0 ms after the game reads A, about 1 in 14 at 10 ms.
5. On file select:

| The near-miss slot | Do |
|---|---|
| empty | put RESCUE back, try again |
| a file | load it, press X. いれかえ (Swap) there = **hit**. Missing = too late, put RESCUE back |

6. Save the hit on another slot and copy the file to the PC.

## Way A, if the file can't be read
Same card and same try, but press B **once**: hold Up, B about 0.1 s after landing (frames 245 to 247 after A is read; 241 is the first one that counts), or on beat 6 if the first note of the inn music is beat 1. After each try load the slot and press X: 760 coins = too early, use the slot again. 829 coins with いれかえ (Swap) = hit. 829 without = too late, use the next old slot. When all three are used up, put START back.

## What is unproven
- Nothing here has been done on a console.
- **Reading and putting back the save file while the game sits on file select.** The FxPak Studio readme lists checkpoint, restore and .srm export of the cart's save RAM. It was not tested, no cart was connected. Copying the .srm from the SD card would also do.
- The hand spread. 10 ms comes from ChessScholar's 10 to 20 tries on the 1.94 ms window. At 20 ms no version here is below 100.
- The Resets here ran in headless Snes9x with a stop in the middle of the frame. The windows of both Resets were found in BizHawk earlier; these rounds were not rerun in BizHawk.
- Trades: from 829 coins they were run with buttons, from 823 coins they are only summed.
- If the landing is on one of 4 points right after the party size, Bowser's number stays in the unused 4th place of the party list. The game shows 3 members.


## Files
Scripts: [scripts/by-hand/swap-read-save-file](../../scripts/by-hand/README.md#swap-read-save-file). `read_save.py` only reads copies of save files, it never writes to them. The prepared card itself is not in the repository, because it was played on from the practice saves.
