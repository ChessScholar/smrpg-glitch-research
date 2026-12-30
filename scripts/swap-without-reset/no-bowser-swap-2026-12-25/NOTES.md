# Swap screen with no Bowser file (Dec 25 2026)
Headless Snes9x, JP 1.0 + US. Labels and short results are in the log, "Swap screen with no Bowser file".

## Where it stands
- B, files from one playthrough, Bowser joins 3rd as normal: the whole chain runs on both versions, one run each. FORCED, because the two halves of the save were joined by script. The real reset has not been run.
- B into the story skip (two swaps in the Moleville inn, then Smithy's Factory): works on both versions, one run each.
- A, no Bowser at all: the swap screen opens with Mario + Mallow, but only from a slot filled with FF by hand. No way to get that slot in the game was found.

## Next steps, in order
1. Real reset for B in BizHawk (SubBSNES core), JP then US, 3 of 3. New file: 009, wait 79 before the hop. Old file: 015, wait 78. Cut 3E8-3F0 (9 cuts, 22 us). Wider but not played on: 009 (wait 36) over 012 (wait 2), cut 41F-432 (20 cuts, 50 us).
   "Wait" = frames after 60 idle frames from the preset, then Up 10, 4 idle, B 10, B+Up 9, 250 idle, then the save menu (mk.py). BizHawk waits can differ by a frame: check byte 3D4 (122 new, 140 old for 009 over 015).
2. A separate check repeats it from the written inputs.
3. For A: what an unused slot of a real cartridge holds. A dump of a slot that was never saved to would settle it.

## Files
- cards/: XX_new_009.srm, XX_old_015.srm (button-made saves in slot 1, other slots FF), XX_mix_009_over_015_cut3EC.srm (the joined file), joined_XX.st (Bowser just joined), skip2_XX_end.st (in the Factory). .st files are for the headless Snes9x only.
- scripts/: usrun.sh runs the whole walk for B. back.py, skip.py, skip2.py go on to the Factory. mixff.py and ffswap.py are the FF slot test. joinlog.py logs the join frame. win9/win10/win11 find the windows. They import from smrpg-hunt-early3 and need lab.py's paths.
- shots/: ff_* = FF slot test, skip2_* = map and Factory, skip2_JP_ctl_* = control without swaps.

## Walk for B after loading (buttons only)
Rose Town inn 2F, down and out to the map. Map: Down, Left, Left, A, Left, A into Booster Pass. Jump up to area 2, go around the enemy holes (a level 3 party lost a fight there), out to the map, Left, A into Booster Tower. Talk at the door, walk back, Bowser joins.
Then to the skip: map Right, Right (the first press can be lost), A into Moleville, inn, swaps as in SWAP_STORY_SKIP_RESULT.md, Rose Town in and out, Keep in and out, Up, A.

## Limits
Snes9x only for everything here. One run per version. Not tested: a real reset, a console, saving after the skip with this party, Mario alone (001 over 015) beyond loading, the trade from the FF slot on US.

## Follow-up (Dec 25)
The slot full of FF is real: see ../never-used-slot-2026-12-25/NOTES.md. Swap opened with buttons and one reset, no edits.
