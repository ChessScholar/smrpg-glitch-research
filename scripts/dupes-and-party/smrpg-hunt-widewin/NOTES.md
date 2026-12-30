# Widest by-hand cut save: Monstro Town (JP 1.0), Dec 26 2026


## The idea
- Room 144, floor trigger 2078 at about (720,712): Mario drops into the hole, is thrown back up to height 224, the save menu opens by itself. After loading a save made there, holding only Up opens it again with the same position, height and camera. No jump, no box.
- The jump fan (room 18D, event 2063) gives Attack Scarf (51) and Super Suit (45) in one talk when the Super Jump record is 100. Presets from 027 on hold 100. His flags are save byte 482 bits 0-2.
- Old file in slot 1 = before the gifts, 215 coins. New file in slot 2 = both gifts, 515 coins (1 Sleepy Bomb + 3 Fire Bombs sold). Only bytes 65-91, AF, B0 and 482 differ, totals match.
- Cut anywhere from B1 to 482 = 978 cuts = 2.52 ms: gifts in the bag, fan's flags still off, he gives both again.

## Results
- Buttons only from preset 030, no edited save: road, Belome 2, shop and gifts in Snes9x (py/g*.py, f*.py, u*.py), re-saves and Resets in BizHawk. BizHawk makes the same saves byte for byte.
- Real Resets on frame 2 after A, unedited saves: up to about 9200 unchanged, 9296-9297 empty, 9298-10275 hit, 10276 to about 11160 empty, 11200 on = whole new file.
- Whole routine from power-on, random timing (mean 37 ms, spread 10 ms), bz/full.lua: seed 101 hit on try 1, seed 102 on try 5, seed 103 on try 34. Each hit: 2 sets, saved in slot 4, loaded again.
- Hit rate with random Resets, unedited saves (out/ru_*.txt): spread 5 ms 184 of 1325 (1 in 7), 10 ms 116 of 1345 (1 in 12), 20 ms 61 of 1399 (1 in 23). About 72 seconds per try, so 9, 14 and 27 minutes per hit (calculated). An earlier edited save gave the same odds: 174 of 1288, 229 of 2621, 56 of 1377.
- Sloppy Up press (py/z1.py, Snes9x): 46 of 48 saves identical. B during the drop: no save menu.
- No third set worked out (py/trade.py finds no sell trade of up to 8 items from the slot after a hit).

## ChessScholar's hit and the walk to the hole (Dec 26, later)
- HUMAN, original cartridge and console: ChessScholar got the second set by hand in under 10 tries (ChessScholar's own count). On the video: out of the small room 10B, straight into the hole, save slot 2, load slot 2, Up, save again, load slot 2, Up, slot 4, A + Reset. Super Suit on Mario and Peach, 2 scarves.
- ChessScholar's extra step (world map and back, then straight in) does NOT change the time from A to the start of the save: first changed byte at Reset number 9205 to 9229 in 24 checks with load + Up, small room, or world map (under 0.06 ms).
- It does fix the camera bytes. 3D8-3DD, 3DF, 3E6, 3E7 depend on the walk to the hole and stay after load + Up + save. The first guide missed this: if the old and new file walked differently the stretch is B1-3D8 = 808 cuts = 2.08 ms, not 2.52.
- Out of 10B (door at (784,677)) with Down+Left held into the hole: 104 of 104 saves identical, run or walk, early or late press (py/b4.py). Uneven first frames change it (py/b3.py). World map not needed, but it changes 432, 49D, 4CE, so do it for both files or neither. After sloppy street walks first: 9 of 9 identical, and the second save of the new file is not needed (py/b6.py).
- Hits, 10 ms spread: small room or map for both files 362 of 3945 (1 in 11), different walks 183 of 2638 (1 in 14). Cards bz/img/w_room.bin, w_map.bin, w_street.bin.
- Swap: no gain (reasoned from the notes, not tested). The corner routine and Mario's Pad already fix the camera; what is left there is the block height on the jump and the 0.32 ms.

## Limits
- Swap without Bowser: no help. Over presets 000-015 the longest stretch that turns it on and still keeps some old story is 0.08 ms (calculated, py/sw.py), and the party is the late one. The known 0.32 ms stays the best.
- Story skip: no. A cut at CF-3C0 (1.94 ms, calculated, totals not matched) puts late stats and items into an early story. That is a power boost, not a skip.
- Earliest arrival found: after Land's End and the second Belome fight, 5 stars. Searched: the normal road only.

## Preset check
- ROM SHA1 a9cd97041c4f8acf135d1ffb0a172748b5b976de = BizHawk's own entry for the Japanese game. All 55 presets: 32 KB plain saves, valid checksum, slots 2-4 all FF, no odd items, coins or FP.
- Oddity: Peach's level 10 (preset 024 on) has Mallow's level 10 numbers, Mallow got nothing for level 7, Peach's level 14 (040) has a Geno or Mario line. FORCED normal fights gave correct stats. IDEA, untested: level-ups from a star run.

## In short (as written for the log)
REAL (JP 1.0, HUMAN timing simulated, emulators only): second Super Suit + Attack Scarf by a Reset during the save in Monstro Town, 2.52 ms, no jump, 1 in 12 with 10 ms spread, 3 of 3 rounds; from preset 030, buttons only; saves out/U_O.bin (slot 1) and out/U_N.bin (slot 2), inputs in the guide and bz/full.lua. ChessScholar hit it by HAND on an original cartridge and console on Dec 26, under 10 tries. Walk into the hole from the small room 10B with Down+Left held for both files, or the stretch drops to 2.08 ms.
DEAD for Swap without Bowser and for story skips: from Monstro Town the longest Swap stretch over an early file is 0.08 ms (calculated); useful only for late stats and items in an early story, 1.94 ms (calculated).
