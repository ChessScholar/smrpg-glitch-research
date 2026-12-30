# Mario's Pad cut save in a second emulator (JP 1.0, Snes9x), Dec 25 2026

Question: does the cut save (slot 1, byte 455, never-used slot) also load outside BizHawk's SubBSNESv115+ core?
What would have proved it wrong: same 455 bytes in the slot, and file select shows the slot empty or refuses it.

## Answer
Yes. Headless Snes9x (snes9x_libretro.dll, plain build, 53d178b9...), 3 of 3 from power-on, buttons and one Reset, no save states, no memory edits during the run.

| Reset after this many main CPU instructions | Save bytes written (hex) | Sum off by | File select |
|---|---|---|---|
| 8500 | CD | -30034 | empty |
| 9057 | 454 | 255 | empty |
| **9058** | **455** | **0** | **LV 1, a star, no place name; loads in Mario's Pad (3 of 3)** |
| 9059 | 456 | -252 | empty |
| 11500 | 7FE (all) | 0 | normal save with place name |

One byte off gives the same 255 and -252 as BizHawk (9245 and 9247 there). 9058 belongs to this run in Snes9x, 9246 to 0xwas's file in BizHawk.

## How
- Inputs of 0xwas's movie up to frame 16192 (not in this repository), lined up again at each room or screen change. Only the two fights needed a shift of 1 frame. Snes9x runs a few frames shorter (menu ready at 16,180, not 16,193).
- With the same frames the save differed in 5 bytes (3D4 jump height, 3D8/3DA/3DC camera, 497), and no cut fits. Other frame counts in the last walk (wait 1, Left+Y 112, Down+Y 2, Down+Left+Y 4, with B 1, Down+Left+Y 3, Up+Left+Y until the menu) make bytes 000-454 equal to BizHawk's. Then 455 fits, as in BizHawk.
- py/hook.py: Snes9x's own Reset only works between two frames, and here the whole copy sits inside one frame. A counter in front of the core's instruction handlers stops the frame after N instructions, like a debugger breakpoint. Then retro_reset (Snes9x's normal Reset) runs. Save memory is not touched.
- py/final.py TAG N: one run from power-on. Results in out/run_*.txt, pictures out/fs_*.png (file select) and out/in_*.png (after A on slot 1).
- Save memory at power-on: Snes9x fills it with 60 by default. It was filled with FF before the first frame, the same as starting with an all-FF .srm. With the default 60 this cut was not tried.

## Limits
- The breakpoint was added for this test, so a normal Snes9x window cannot do this. BizHawk's SubBSNES core has the mid-frame Reset built in.
- Not tried: Mesen 2, ares, lsnes (none on the PC, nothing was downloaded). US version. The rest of the TAS after the load.

## In short (as written for the log)
- REAL (JP 1.0, TOOL-ONLY, 3 of 3 from power-on): the Mario's Pad cut save (slot 1, cut 455, all-FF slot) also loads in headless Snes9x with its own Reset, stopped mid-frame by a breakpoint after 9058 instructions. 9057 and 9059 fail with the same sums as BizHawk (255, -252). So it is not a quirk of BizHawk's bsnes core.
  Inputs: smrpg-second-emulator (out/ready.st button list, then A, py/final.py). Save memory filled with FF before power-on (Snes9x default is 60). A normal Snes9x window resets only between frames and cannot do it here.
