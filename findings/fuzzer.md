# Random-button testing (fuzzer)

## Glitch fuzzer (Dec 25 2026). Headless Snes9x, JP 1.0 + US. Files: smrpg-glitch-fuzzer (scripts, out)
- TOOL: presses random buttons and checks memory for changes that should not happen. False alarms on normal play: 0 in 755,902 + 754,619 frames (both ROMs).
  Corrected: it now finds the known FP wrap below by itself on both versions, in 2 of 3 passes over the state that can show it (JP 1.0 seed 14, US seed 11). Earlier JP 1.0 seeds missed it in 4.8M frames.
  Limits: a quiet run does not rule a place out, so never log DEAD from one. Its checks were repaired at 00:29 on Dec 25; quiet runs before that don't count for menu stats, menu coins, empty save blocks, soft locks or item gains in sweep.py.
- Not found in the pause menu, not ruled out (sweep.py, 60 min, Dec 25, after the repair): 0 new hits. JP 1.0 seed 14, 3,791,434 frames; US seeds 11 to 13, 11,669,767 frames.
  States: 8 after-fight states (000, 002, 005, 013, 014, 049, 050, 052) on both; 48 of 55 plain saves once, US only (not 016, 017, 019, 030, 032, 042, 043). Random and repeated buttons, 450 frames per try.
- REAL but KNOWN (US + JP 1.0, HUMAN, 3 of 3 in Snes9x, buttons only from save 052): pause menu FP wrap with Peach's 7th move. Open Equip first, then Special, Peach, Up once, someone hurt. Y confirms as well as A.
  27 FP ends at 251, 33 FP at 249. Inputs: out\hit_US_052_full.json, out\known_JP_052_full.json, out\recipe_JP_052.json. Not the same as the battle FP wrap under "Page 2 FP cost in battle".
- REAL (known glitch, 2021 route notes; was FORCED here), HUMAN, US and JP 1.0, 3 of 3, buttons only from save 051: a special on page 2 of the battle list costs the FP of the page 1 special in the same row. Peach's Shocker costs 2 FP, not 8.
  Peach's turn: Y, wait 40 frames, Right, wait 30, Y, wait 30, Y. Inputs: out\recipe_battle_US_051.json, out\recipe_battle_JP_051.json. The wrap below 0 FP was not reached with buttons. Snes9x only.
- TOOL (Dec 25): battle menu search sweepb.py found that glitch by itself in 30 minutes, 6 times on JP 1.0 and 2 on US, all 3 of 3 from plain saves 051 and 052. 0 false alarms in 752,485 JP and 760,842 US frames of normal fights.
  It sees wrong FP charges, FP or HP above max, items or gear changing wrongly, and stuck fights. It can't see wrong damage or a free turn.
- Not found in battle menus (sweepb.py, 173 emulator minutes, Dec 25): any new hit. US seeds 31-33, 41, 43, 8,612,339 frames, 76 of 96 fight states; JP 1.0 seeds 34, 42, 2,653,218 frames, 26 of 41. Not ruled out.
  Ordinary fights from 23 saves (002 to 052), no bosses, mostly one pass per state. First turns on both versions; low FP, fallen member and fallen enemy on US only. Blind to wrong damage and free turns.
