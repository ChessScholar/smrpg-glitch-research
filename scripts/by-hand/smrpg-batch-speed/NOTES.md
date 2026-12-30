# Faster batches, SMRPG JP 1.0 (Dec 26, 2026)
Graphics card rule, set before measuring the work per frame: not worth it if (a) the Swap tests can be answered in about a minute on the CPU, or (b) the paper speed is under 10 times this CPU (about 8,600 frames/s in all, 16 emulators).

## Result
Batches of random tries can be replaced by one table plus arithmetic. Nothing here changes the running job (swap-read-save-file); its files were only read.

### How to use (from py\, card = 0x2000 bytes of save memory)
1. `python table.py CARD OUT.pkl [new slot 0-3, default 1]` : once per card. Loads the new slot, holds Up, presses B on each frame 236 to 312, makes a full save each time, keeps it. One emulator, 37 s with the CPU full.
2. `python odds2.py OUT.pkl` : exact odds for 5, 10, 20 ms and several jump spreads, with and without repaired near misses. About 4 s.
3. `python odds2.py OUT.pkl LOGDIR` : first replays every logged try of try.py by arithmetic and compares. `... LOGDIR 40` shifts all cuts by 40 bytes on purpose, to see that the check notices.
4. Real mid-frame Resets are then only needed for a few dozen cuts and for the 3 full rounds.
Fixed inside: old slots 1, 3, 4, inn room 151, hold Up, B aimed at frame 246.5, mean A-to-Reset 37.7 ms (2nd Reset 35.6). Change these at the top of odds2.py / in table.py for another room.

### Checks
- Known case, run A of swap-read-save-file (real mid-frame Resets, 14 emulators): every logged try replayed, 0 different results (count at the end of this file). With cuts shifted by 40 bytes on purpose: 76 different.
- Two tables with different random waits: all 77 entries the same (72 saves, 5 presses that come too early).
- 2nd Resets in log/r: 24 of 24 as calculated (hit exactly for cuts B1 to 3D4).
- About 2% of loads take one frame longer (16 of 805 tries that can tell). It is in the odds.
- Shared assumption: try.py and odds2.py use the same timing (byte 3C7 at 29.26 ms, 2.566 microseconds a byte). This is no console check.

### Where the time went
- BizHawk: not used in the current job, all headless Snes9x with a mid-frame Reset.
- One try = about 1,311 frames plus about 24 to find the spot. All of it is replaced by the table.
- Drawing and sound were already off. Sound mixing off as well: no clear gain (559-732 against 636-737 frames/s, CPU full). Picture and sound on: 423-517. End state of the game the same in all 4 settings.
- Saved states: load 0.65 ms, save 0.47 ms, not a factor. Python itself about 10%.
- Best number of copies: NOT measured, the CPU was never free. One emulator alone gave about 950 frames/s, 14 to 16 together about 8,000 in all, so more than 16 can't help.

### Predictions for the queued whole rounds (written before they ran)
B mashed, near misses repaired, 10 ms: 93 tries in all (85 + 8). 5 ms: 62. 20 ms: 171. One Reset only, 10 ms, jump spread 1 frame: 1 in 99.

## Graphics card: NO for the Swap tests (both rules above failed)
- Found, all NES or older: multitap (365,003 frames/s, 65,536 copies, random input, RTX 5070), qncore (up to 907,490, one cartridge type), NeSLE, nes-swarm, CuLE (Atari), nvgb (Game Boy, no numbers). Speeds are the authors' own. Super ZSNES: press says SA-1 since v0.300; it uses the card for the picture, one game at a time.
- Not found: any SNES or 65816 core for a graphics card (6 web searches, 9 GitHub repository searches).
- Work per frame, measured with the Reset counter: main processor about 12,700 instructions, SA-1 about 58,800. An NES frame is roughly 10,000 (estimate from 29,780 cycles). So 7 times the work, and harder instructions.
- Paper speed on the 4070: 20,000 to 75,000 frames/s, 2.5 to 9 times this CPU. A guess scaled from the NES numbers.
- Memory per copy about 200 to 290 KB (128 work + 32 cartridge + 2 SA-1 + 64 sound + maybe 64 picture), so about 35,000 to 50,000 copies in 10 GB. Memory is not the limit.
- Copies that do different things: NeSLE measured 6.3 times slower with random buttons than with equal ones. multitap and qncore numbers already have random buttons.
- Must be emulated: both processors, shared memory and its waits, copy hardware, screen timing without the picture, sound chip handshake. Check: same buttons in Snes9x, memory compared after every frame, then cuts against BizHawk.
- Needs the NVIDIA CUDA kit and a C++ compiler, neither found here. Nothing was installed or run from the internet.
- Could be worth it later for wide random searches (the field search was 142 million frames, about 5 hours at 8,000 frames/s).
Sat Dec 26 2026
replayed 5764 logged tries by arithmetic: 0 different results, 25 different heights, 52 hits in the log
empty/empty:980 early/early:2342 late/late:2390 HIT/HIT:52

seconds 0.25
spread  5 ms, jump 1 frames   one Reset: 1 in  65.4   with near misses repaired: 55 tries in all (53 first + 1.8 second) early 37.5% empty 24.7% late 35.9% NEAR 0.4%
spread 10 ms, jump 1 frames   one Reset: 1 in  99.4   with near misses repaired: 83 tries in all (81 first + 2.7 second) early 41.7% empty 16.4% late 40.6% NEAR 0.3%
spread 20 ms, jump 1 frames   one Reset: 1 in 183.1   with near misses repaired: 153 tries in all (148 first + 5.0 second) early 45.5% empty 9.0% late 44.9% NEAR 0.1%
spread 10 ms, jump 1.5 frames one Reset: 1 in 121.8   with near misses repaired: 87 tries in all (82 first + 4.6 second) early 41.7% empty 16.4% late 40.6% NEAR 0.4%
spread 10 ms, jump 2 frames   one Reset: 1 in 145.9   with near misses repaired: 89 tries in all (83 first + 6.0 second) early 41.7% empty 16.4% late 40.6% NEAR 0.5%
spread  5 ms, jump mashed     one Reset: 1 in 137.9   with near misses repaired: 62 tries in all (56 first + 5.4 second) early 37.5% empty 24.8% late 35.9% NEAR 1.1%
spread 10 ms, jump mashed     one Reset: 1 in 209.7   with near misses repaired: 93 tries in all (85 first + 8.2 second) early 41.7% empty 16.5% late 40.6% NEAR 0.7%
spread 20 ms, jump mashed     one Reset: 1 in 386.5   with near misses repaired: 171 tries in all (156 first + 15.0 second) early 45.5% empty 9.0% late 44.9% NEAR 0.4%
seconds 4.55

## 012 over 016 against 015 alone (py/q12.py, Dec 26)
012 over 016 has 48 cuts at equal height with the shop trade and also with 1 Mid Mushroom taken out of the save data (edited, no real Reset), 14 at heights 46 and 4B. Calculated at 10 ms: single press 1 in 252 (1 frame) or 294 (1.5), mashed 425. 015 alone: 99, 122, mashed 210. Single press beats mashing up to a spread of about 3 to 4 frames.

## ready/SWAP_015_READY.srm (Dec 26, py/ready.py)
First 8,192 bytes of card_ON.bin. Slot 2 new (829 coins), slots 1, 3, 4 old (760), all height 45. setup.py with buttons only, seed 11, gave the same bytes in all 4 slots; not rechecked: how start_card_sloppy.bin was played from preset 015 (one fight).
From this file: 2 of 2 aimed mid-frame Resets (cuts 405, 424) loaded with 829 coins, 3 members, no Bowser, Swap screen opened (out/ready0_swap.png). Late try repaired from slot 3: same bytes again.
Mario lands at frame 238, first press that counts 241, lowest height 245-247 and 309-311. First note of the inn music at frame 158, beats every 30 frames.
Old save remade by hand with the same press: 10 ms 1 in 111 (1 frame) or 152 (1.5) instead of 99 or 122 (py/repair.py).
