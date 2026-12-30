# Reset Instruction numbers: how to find one, and why a cut fails (JP 1.0)

A cut save in BizHawk is a Reset plus a **Reset Instruction number** on the same frame (core SubBSNESv115+). The number says after how many CPU instructions of that frame the Reset lands.

**A number fits one exact set of inputs.** After any change before the save, even one extra frame, search again with `scripts/lua/find_reset.lua`. It finds the range itself.

Example, one movie with only the wait before A changed (each found by a new search):
| Extra frames before A | 0 | 1 | 2 | 3 | 10 | 30 | 60 | 120 | 300 | 600 |
|---|---|---|---|---|---|---|---|---|---|---|
| Number that works | 9246 | 9070 | 9055 | 9062 | 9070 | 9070 | 9054 | 9054 | 9062 | 9063 |

## Why a cut can fail in TAStudio, most likely first
1. The number was copied from another movie.
2. The search range was too small. 9080 to 9240 is not enough.
3. The Reset column is hidden or off. F is Subframe, not Reset. Reset and the number belong on the same frame.
4. Inputs were pasted from a movie with a different number of columns, so every button moves over by one.
5. Something changed before the save.
6. "Read only" was off while a savestate was loaded (this damages the .bk2 for good), or a cheat was on.

Ruled out as a cause: sound on or off, the Stereo or Mono setting, the file name, an old save in the SaveRAM folder, TAStudio itself, a ROM header.

## What the screen shows (Mario's Pad save into a never-used slot)
One too early or too late: slot 1 empty. On time: LV 1, a star, no place name. Whole save: a normal file with マリオの家 (Mario's house). ![early, on time, late](../../images/early_on_time_late.png)

## Second emulator
The Mario's Pad cut also loads in headless Snes9x, 3 of 3 from power-on; one byte early or late gives an empty slot. It needed an added mid-frame Reset, save memory filled with FF by hand and changed last steps. BizHawk numbers don't carry over. Not tested: Mesen, bsnes, ares.
