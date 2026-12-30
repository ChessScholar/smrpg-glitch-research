# Rechecks: attempts to disprove four results (JP 1.0, headless Snes9x, Dec 25 2026)
Own scripts: verify2_*.py. States and pictures: verify2_out\. Run them from the scripts folder. FORCED = memory or the emulator's ROM copy was edited.
None of the four gives Swap, a story flag or a party change.

| Claim | Verdict |
|---|---|
| 1. Running from the beanstalk guard = beating him (rooms 379 and 380) | holds, except EXP, coins and item |
| 2. Losing a wrong-portrait fight in room 195 gives no Game Over | holds, but only the three fighters go to 1 HP, and 5 portraits can do it, not 6 |
| 3. Room 401 pit: no way out | holds in every test (not found, not proven impossible). Two of the known heights were swapped |
| 4. Controller 2 does nothing | holds in every place tested |

## 1. Guard, event 3681, pack 92
Start: save 025. Trigger 3126 patched (FORCED) to jump into the real entry scripts: 20C200 for room 379, 20C22A for room 380. From there buttons only, Mario never placed.

Inputs in 379: walk to (224,402), the vine lifts him to z 160. Hold B 4 frames and steer to the guard at (192,410): he stands on the guard's head (z 174) and the fight starts. Run = B, Down, B. (a4)

- Code: 1EAFA0 tests 7040.1 -> 1EAF73 (movement script 2 on the guard) -> 1EAF77 sees 704A.2 -> 1EAF9D clears it and returns. Back in 3681, 20A3ED (room 379) or 20A3FA (room 380) removes the guard.
- 379: ran 3 of 3. Saved guard bit 40:2E40 FF -> DF. Object 8 (guard) gone, object 9 (the platform he sat on) appears. Winning (FORCED, enemies at 1 HP) 3 of 3: same bytes. (a5)
- Run against win, 40:2D20-2EFF, 40:3000-31FF, 40:3D80-3DFF, 7F:F800-FFFF, party: only 7040 (2 or 0), HP, EXP, coins and one item slot differ. (a9)
- 380: guard reached with buttons, ran 3 of 3, 40:2E41 FF -> DF, against win only 7040 differs. (b1, b2)
- Leave and come back by the real ways. 379 -> hole (3784) -> 378 -> top of the vine (3779) -> 379: guard gone, platform there, after running. 380 -> hole (3783) -> 379 -> vine (3780) -> 380: guard gone, platform there, after running and after winning. (a8, b4)
- Further out, 379 -> 378 -> room 253: bit still DF. (a12)
- The way on works: platform -> second vine -> third vine -> room 380, buttons only, from two run states and one win state. (b5)
- Correction: objects 10 and 11 in bean2.py are coins (event 1838), not vines.
- Losing to the guard is a normal Game Over (14 of 14, back in room 184).
- Limits: entry by the patched trigger. Win control used 1 HP enemies. Leaving and coming back to 379 by buttons was done for the run state only. No save and reload was done, but 40:2D20-2ECB is copied into the save image (C0:0C25-0C2D).

## 2. Portrait fight, events 1332-1337, pack 46
Start: save 017 (Booster Tower, room 201, party Mario, Mallow, Geno, Bowser, level 5). Walked into room 195 with buttons. No HP edit, no placed Mario. Inputs: stand below the portrait, Up, A. Lose by B, B (defend) every turn, 9,600 to 14,800 frames. (c1, c3)

- 1332, 1333, 1334, 1335, 1336: wrong as first pick, lost 1 of 1 each. Result 7040 = 1, back in room 195 with control, 7024 = 0, 7043 = 0, Mario walks.
- HP after each loss: the three fighters Mario, Mallow and Geno at 1. Bowser (in reserve) still 80 of 80, Peach (not in the party) untouched. "Every member at 1 HP" came from the edited HP.
- 1337 is the right first pick (needs 7024 = 0), and after it 7043.0 blocks a second try. Its wrong branch was only reached with 7024 set to 1 (FORCED): same result.
- Code: all six jump to 1EE146-1EE19E, no test of 7040 and no FB command there.
- Controls, same loss method, save 025: walking enemy in room 378 (event 16) and the guard in room 379. Both leave the room for module C3 and come back in room 184, the last save. (c4)
- Limits: controls used save 025, not save 017. One loss per portrait.

## 3. Room 401 pit
Start: the earlier states pit_free.st and pit_arrive.st (save 005, Mario FORCED onto the pipe top in room 301, then real play).

Heights measured
- Floor jump 45.5. Trampoline top 22, highest from it 67.5 (450 jumps, FORCED with event 1582 emptied). (p19)
- Chest: z 54 to 58 and bobbing, top 72 to 76. After it is hit it hops to about z 71 and comes back to exactly the height it was hit at (54, 55, 56, 57 or 58). Its x,y never changed in 3000 frames or after the hit. No sign of it walking. (p1, p2, p14)
- Shy Guy: z 56 always, top 78, also after running from him. So the claim had the chest and Shy Guy tops swapped. (p1, p9, p17)
- Best case is 67.5 against 72: 4.5 short.

Does it matter: yes. FORCED onto the chest (hit or not), a running jump Up+Y+B or Up+Left+Y+B lands on the ledge at 64. Walking jumps fall short. The walk from the ledge to the exit to room 270 was not completed (two 40 s random searches failed). (p3, p23)

Ways tried
- Landing on chest or Shy Guy with the in-air bit set: only works when Mario comes from above the top. No leniency. (p9)
- Overlap: if Mario is inside the chest's box at z 36 to 75 while his in-air bit ($200C bit 6) is clear, the game holds him there and he can jump 45 higher. FORCED only. The bit is cleared by C0:1835, called from C0:12AC, C0:5774 (landing) and C0:CFE0 (a movement command). No way found in the pit to clear it while high. (p5)
- Fight in mid-air (buttons): touches at z up to 46 from the floor, 11 run away from. Mario keeps his height, then falls. No jump in the air. From the trampoline (FORCED touch off) touches up to z 68, same result, best 68. (p7, p8, p24)
- Fight during the chest's hop (FORCED Shy Guy): 5 valid cases, chest rests at the same height. X menu tried at 50 frames after the hit, opened at 33 of them: same. (p14, p15)
- X menu in mid-jump opens, Mario keeps falling afterwards. (p15)
- New idea, arrival: Mario falls from z 160 with no script running (frames 36 to 52), so he could land on the Shy Guy. The Shy Guy is at (915.8,287.1) when Mario passes z 78, and the nearest spots that worked were (924,274) and (928,278). 362 arrivals with different waits and held buttons gave exactly the same position, no landing. FORCED under him: he does land, fight, and after running stands at z 78, but event 3125 (200FC7 = no buttons) still blocks the pad, and a second fight starts after about 90 frames. Winning drops him onto the trampoline as usual. Dead both ways. (p10 to p12, p20 to p23)
- Steering in the fall: none. One frame of control at frame 87 moves him 1 or 2 pixels. (p18)
- Random buttons, 40 s from the pit, 18 s after a run, 40 s from arrival (309 arrivals): nothing above a normal jump.
- Limits: placed on the pipe top, save 005 party only, random searches are short.

## 4. Controller 2
- Only C0:69D5 reads it in normal play ($421A -> $3012, $3016, $301A). C3:0120-0139 copies those to 7E:0012, 0016, 001A in the menu module.
- One real reader found in the C3 map: C3:768C, the button wait of the hidden pause menu tutorial, reads $16. But C3:73A7-73A9 writes controller 1's buttons there first.
- At a tutorial text wait: controller 1 A or B moves on, controller 2 A, B or Y does not. (j4)
- Same controller 1 script, controller 2 idle or mashed, all of WRAM, I-RAM and the first 32 KB of BW-RAM compared: pause menu, tutorial (5000 frames), field, rooms 195 and 379, two fights, power on, file select. Every time only the six copy addresses differed. (j2, j3)
- At start-up C3:4683 also checks for a multitap (C9:E025). Not tested with one.
- Limits: minigames were checked in code only (C3 map), not played. The SA-1 map has possible matches that were not sorted out.
