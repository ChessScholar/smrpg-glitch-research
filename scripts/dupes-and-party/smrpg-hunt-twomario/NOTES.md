# Two Marios in one party (JP 1.0, Dec 26 2026)

Steps: docs/dupes-and-party/two-marios-steps.md. Scripts: py/ (legs.py, legB.py, partC.py, partD.py = the 3 runs; mar6.py, mar8.py = Peach as 6th; ko.py = knockouts; plat.py = box heights; five.py). BizHawk copies: bz1 to bz3. Pictures: out/run*_fight.png, out/run*_menu.png, pics/.

## Result
- 3 of 3 full runs from preset 015, buttons and real Resets only, no memory or save edits, seeds 31, 32, 33. Resets aimed by script at 29.1 to 30.8 ms after A, not human timing. The card moved between Snes9x (walking, fights) and BizHawk 2.11.1 SubBSNESv115+ (Resets).
- Tries per hit: first Reset 3, 2, 8 (4 + 4); second Reset 7 (4 + 3), 4, 1.
- Each run: after-Bowser save over before-Bowser (cuts 453-59C, 330 cuts, 0.85 ms), Tower scene again, second Reset (cuts 3C8-59C, 469 cuts, 1.2 ms), scene a third time = 6 members (0 4 3 2 2 2), save + Reset + load = 0 4 3 2 2 0, Swap 5<->6 and 2<->5 = 0 0 3 2 4 2, fight in Booster Pass won, save + Reset + load = 0 0 3 2 4 0.
- No disproof by a separate check yet. Nobody has done it by hand.

## The fight
- Two Marios stand on the screen, each has his own turn and his own HP during the fight.
- EXP is paid once per listing: 8 EXP gave Mario +16 with two Marios, +32 with four (party 0 0 3 4 0 0).
- FORCED (HP edited): one Mario knocked out, the fight goes on, he comes back with 1 HP. After the fight both show the HP of the Mario in the first place (7 and 30 gave 7; 0 and 20 gave 1). Both Marios out while Geno stands: the fight goes on. All three out: the fight is lost.
- On the field you see one Mario.

## Other route: one Reset, then Peach
- FORCED (preset 019 with a second Bowser as 5th member, a script pointer patched to start the scene, HP kept full): Peach joins as number 6 after the cake fight and the scene ends normally.
- Code only (C0:B6A7, C0:B5B6): in the Mushroom Kingdom she is removed if she is in the list (first match, size - 1); if not, nothing changes. She then joins at the end again.
- To lose nobody: before saving, put the extra Bowser in the last place. Only 5 places are saved, the 6th loads as Mario.

## Odds
- Measured Dec 25 with random timing, 10 ms spread: first 1 in 95, second 1 in 64 (glitch-research/tower-double-join-2026-12-25).
- New: which box height each jump frame gives at the inn (plat.py). Three jump frames in a row give the lowest height 45, and the block repeats every 64 frames. Calculated: jump spread 17 / 25 / 33 ms makes both heights equal 76% / 52% / 38% of the time. With 5 ms gap spread the first Reset is 1 in 29 / 42 / 57, with 10 ms 1 in 44 / 64 / 87. A steadier jump helps as much as a steadier Reset.
- Save byte 497 (70A7) is 0 to 2 at random in a walked-up save and 1 after load + jump + save. If it differs the first stretch shrinks to 69 cuts. So load slot 3 and save on slot 1 once before the first try.

## Looked at for something easier, not found
- All joins compared by how late their "done" mark sits in the save: Mallow 173 cuts at most, Geno 144, Peach 117 to 139, Bowser 330 (older notes, not recomputed).
- Late 5-member save (presets 020 to 054) over a before-Bowser save (011 to 015): longest stretch 51 cuts, 0.13 ms (py/runs.py).
- Save menus that open without a jump: only the Monstro Town hole (event 2078) and the debug room (3090), so none before Bowser (script search).
- IDEA, TOOL-ONLY: a 5-member save over a New Game save cut at 3C3 to 3C7 (up to 5 cuts, about 0.01 ms) leaves size 5 with Marios in the empty places. FORCED: a list of five Marios loads and shows in the menus (py/five.py).

## In short (as written for the log)
- REAL (JP 1.0, emulators, 3 of 3 full runs, buttons + real Resets aimed by script; HUMAN by calculation only, no disproof yet): two Marios in the front three, fight won and saved, from preset 015. Two Resets (0.85 ms, 1.2 ms), three Tower scenes, save + load turns the 6th member into Mario, Swap brings him forward. EXP counts once per Mario in the party. Folder smrpg-hunt-twomario (STEPS.md, NOTES.md).
- FORCED (JP 1.0): with two Bowsers from one Reset, Peach joins as 6th at Marrymore, so the second Reset isn't needed. Mushroom Kingdom part is code reading only.
