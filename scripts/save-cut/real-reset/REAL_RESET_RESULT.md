# Real reset partway through a save, in an emulator (Dec 24 2026)

**Yes. JP 1.0 and US, 3 of 3 runs each, from power-on. TOOL-ONLY. No memory, coin or item edits.**
A reset during the save left a file with Mario + Mallow and the Swap command. It loaded, and the swap put new gear and items in the bag.
It is not a skip: the file being overwritten must come from after Bowser joined.
This counts as REAL only if a timed Reset is allowed as an input. It has not had a separate check yet.

## In short (as written for the log)
- Pending disproof (JP 1.0 + US, TOOL-ONLY, no edits, 3 of 3 each): save 008 Rose Town over 044 Magikoopa and reset during the copy at cut 3E8-3F2 (11 instructions, about 27 microseconds calculated). The file loads in L67 with Mario + Mallow + Swap; Down x172 and a swap adds gear FD 06 04 07 0B 07 0E 07 11 07 and items 16 07 25 07 2D 07 37 07 3D 07. The old file must have Bowser, so not a skip.
- Checksum needs no coin or item edits: file byte 3D4 changes with the frame Mario touches the save block (45-BB hex, rough range), so the wait before the jump sets the sum. Files, inputs and scripts: glitch-research/save-reset-2026-12-24/real-reset.

## Setup
- BizHawk 2.11.1, core SubBSNESv115+, which has a "Reset Instruction" input: it runs that many CPU instructions of the frame, then resets. It runs this game with its SA-1 chip.
- Own copy in smrpg-hunt-realreset, own config and save folder (saveram_private). Path confirmed before the first in-game save. All 524 .srm/.SaveRAM files found under SMRPG_Stuff and the ROM folder had the same MD5 before and after.
- Start card: slot 1 = 044, slot 2 = 008, slot 3 = 044 (spare). the preset files, bytes unchanged, placed together on one card. The JP files were also used on the US ROM.

## Inputs (chain.lua)
1. Power on. From the 4th wait of 70 frames, tap Start (2 frames, then 1) after each wait, 16 waits in all. This loads slot 2. Wait 60.
2. Wait 6 frames (42 also worked on JP). Up 10, wait 4, B 10, B+Up 9. Mario lands on the save block. Wait 250.
3. JP: Left (US: Up) 3 frames for slot 1, wait 30. A 2, wait 45. Up 2 (Yes), wait 20.
4. Hold A. On the 2nd frame reset at instruction 10121-10131 (JP) or an 11-wide window on US that moved between runs (seen at 9786-9796 and 9793-9803; in the separate check 9802 worked and 9794 was too early). Scan for it in each run.
5. Start through the title, A on slot 1. X, Swap, lower member, A, Right, Down x172, A, B, B.

## What was measured
- Copy: runs in the 2nd frame after the final A, one instruction per byte, JP instructions about 9124 to 11170.
- 33 resets at even steps, 16 of them during the copy: always new bytes up to a cut, then old bytes. No damaged byte.
- JP scan of 173 resets in a row: only the 11 at cuts 3E8-3F2 passed the checksum (a copy of the check). 7 misses were booted (5 with the wrong wait, 2 with the wrong cut) and the game marked the slot empty each time.
- Re-saving 008 is not byte-identical to the preset: 3D4 (depends on timing), 3E0/2/4/6 and 497 differ, and 40A at some waits. That is why the offline pick (cut 41B) no longer fits, and 3E8-3F2 does.
- 3D4 is I-RAM $3044. It rises and falls smoothly, probably the block's bobbing (guess).
- Offline, using that byte alone, 459 of 624 early/late pairs have at least one passing cut. Widest: 015 over 016, 27 cuts. Only 008 over 044 was run.

## Only real hardware can settle
- Whether a reset damages the byte being written. This emulator resets between instructions, so it cannot show that.
- Whether a reset can be timed to 27 microseconds, and on the right frame for 3D4. A person can't aim that; it would be luck.
- Whether power-off acts the same.

## Not run
Moleville path (010 over 012), wider pairs, the item cut (CF-3C0), the US preset files on US.

## Pitfall
BizHawk's rewind was set to a 32 GB buffer in the copied config. The copy reached 15 GB before rewind was turned off. Turn it off in any private copy.

# Follow-up: the button reset, L+R+Start+Select (Dec 25 2026)

**DEAD for cutting a save, JP 1.0 + US. Only the console Reset button can do it.** A Reset counts as an input here, so the hard reset version can be labelled REAL, TOOL-ONLY.

## Order seen in the emulator, frame by frame (same on both)
Frame 4 (final A): combo check, then interrupt off. Frame 5: copy (2046 bytes), interrupt on, no combo check. Frame 6 on: combo check every frame.
So changing the frame Mario saves on can't help. Bank C3 has one copy instruction and one caller for it.
Scripts: lr2*.lua, lr4*.lua, code.py.

## Correction to the inputs
The wait before the jump can shift by a frame between power-ons. In one JP run a 6-frame wait gave 3D4 = 70, not 74, so 7 was probably right there (not run). Later 6 gave 74 again. Check 3D4 before trusting a wait.
