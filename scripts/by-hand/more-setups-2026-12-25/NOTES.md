# Is there a faster by-hand setup for Swap without Bowser? (JP 1.0, Dec 25 2026)

Compared with the corner routine (preset 015 alone, 0.32 ms window). US not tested. No console test.

**Answer: no better pair of saves or save spot found. One small gain for the same saves: press B on the 6th beat of the inn music.**

## 1. The window can't get past 0.37 ms with one Reset
- Earliest cut that gives a party without Bowser: 3C3 (the party size byte 3C2 must be new). Cut 3C2 still loads 4 members.
- Latest cut that keeps Swap: 452. Cut 453 has no Swap on the menu.
- FORCED, Snes9x, one load each at cuts 3C2, 3C3, 3C7, 452, 453 (mixed by script, sum repaired). `first_cut.py`
- That is 144 cuts x 2.58 us = 0.37 ms. The corner routine uses 125 (3C7-443). The missing ones: 4 because byte 3C6 (leftover 4th member) differs, 15 because story flag byte 443 differs. The two saves can't agree on those bytes, because Bowser joining changes them.
- Swap bit $7062.2: the only long read of 40:3062 in the JP ROM is C3:157B. Event 1331 (room 202, Bowser joins) is the only script command found that sets it. The load copies the flags over whole, so nothing sets it from other save data. `bit.py`

## 2. The jump height can't be made to repeat with a button trick
Height byte 3D4 must be equal in both saves. A jump timed by eye matches about 0.39 of the time (calculated, 2 frames spread).
- Every save block in the game uses event 80, movement 120 (42 rooms). The other three scripts that open the save menu are in Monstro Town (2078), the debug room (3090) and one with no home found (2561). `sv1.py`, `sv2.py`
- Tested in Snes9x at the Moleville inn, no effect or no help: B, X, Start, Select, L, R, Y or A held or tapped during the load; short hops (B for 1 to 14 frames always reaches the block); leaving the save menu and jumping again (the block keeps its rhythm).
- New fact: after closing the X menu, a B press from about 20 frames after the close is stored, and Mario jumps on the first free frame (d = 21 to 43 all gave the same height). It doesn't help here, because the block's position is then set by when X was pressed.

## 3. Time per try (calculated, simulation `sim2.py`)
- Reset to walking: 765 frames (12.8 s) with Start mashed. Reset to the last A: about 18.5 s, about 20 s for a person.
- Minutes to a hit, gap spread 10 ms: 132 with jump spread 2 frames, 76 with 1 frame. Gap spread 5 ms: 88 and 52. Gap spread 20 ms: 244.
- Looking at slot 1 after every try is faster than looking once per round (132 against 146 min).
- A level difference between the saves would save 10 to 18% of the time. Not worth about 9 fights and the hidden byte C8.

## 4. Steadier cue
- For A: no. Taking away the once-a-frame luck completely would only go from 191 to 171 tries at 10 ms spread (125 to 85 at 5 ms). No cue found that a person could follow better than a direct A-then-Reset roll.
- **For the jump: the inn music restarts with every load.** Tempo 120, one beat = 30 frames. First note at frame 158 after picking the file, beats at 188, 218, 248, 278, **308**. B at frames 306 to 308 gives the lowest block (height 45), 305 and 309 give 46, 304 and 310 give 47. So: count the first note as 1 and press B on 6. `aud.py`, sound from Snes9x.
- Match rate, calculated: on the beat with 1 frame spread 0.77, 1.5 frames 0.52, 2 frames 0.38. By eye with 2 frames 0.39. So it only helps if keeping a beat is easier for the player than timing the landing. A TV that delays the sound shifts it.
- Doesn't work after looking at the X menu: the block stops there and the music goes on.

## 5. Other pairs
On paper only (rank.py and the earlier notes): nothing beats 015 alone. Any later save changes script bytes 3F0-40A and flags, which cuts the window to 0.12 ms or less. The 012 pair is in earlier-start-012-2026-12-25.

## 6. Tries in BizHawk (SubBSNES core)
- 5 old saves and 40 new jumps with B on the beat, spread 1.5 frames (25 ms): height matched in 45% of the tries.
- Random Resets on those jumps, gap spread 10 ms, not aimed by the script: **40 hits in 7,495 tries, 1 in 187.** Also 3,117 too early, 3,076 too late, 1,262 empty slots.
- With matching heights 34 hits in about 3,357 tries (1 in 99), without 6 in about 4,138 (1 in 690).
- So the calculated 1 in 191 for the corner routine holds up. The beat at 1.5 frames spread is about as good as the eye at 2 frames. It only wins if the spread gets close to 1 frame (17 ms): about 1 in 110, calculated.
- Each try started from an emulator state at the last Yes, so this checks the odds, not a whole run. Files: `tries.txt`, `beat_log.txt`, `reset_log.txt`, `runbeat.sh`, `runreset.sh`, `beat.lua`.
- The first run of 641 tries was thrown out: the script pressed buttons before the save menu had faded in, so no save was running.
- Whole routine from power-on with the beat: 1 of 1 run reached the Swap screen with 3 members, on try 2 (corner re-saves, copies, tries, buttons and Resets only). Resets there were aimed by script at 29.0-29.8 ms. `e2e_beat_41.txt`. Not 3 in a row.

## In short (as written for the log)
- DEAD (JP 1.0, code + FORCED edge test): a window wider than 0.37 ms for Swap without Bowser with one Reset. Cuts 3C3 to 452 only, 144 of them. The corner routine already uses 125.
  Swap bit: read only at C3:157B, set only by event 1331. Files: save-reset-2026-12-24/more-setups-2026-12-25.
- DEAD (JP 1.0, tested at the Moleville inn): making the save block height repeat with held buttons, short hops, the X menu or the save menu. All 42 save blocks use event 80 and movement 120.
  Side fact: B pressed while the X menu fades out is stored and makes Mario jump on the first free frame.
- IDEA (JP 1.0, HUMAN by calculation, worked in 1 of 1 whole emulator runs): corner routine with B on the 6th beat of the inn music after a load (first note = 1, 2.5 s later). Same saves, same 0.32 ms window. Better than timing the landing only if the player's spread is close to 1 frame.
- Odds check for the corner routine (JP 1.0, BizHawk, jumps on the beat with 25 ms spread, random Resets with 10 ms spread, started from states at the last Yes): 40 hits in 7,495 tries, 1 in 187. The earlier figure of 1 in 190 was calculated.
