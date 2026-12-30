# Hitting Swap by hand on console (JP 1.0)

How cut saves work and which ideas are dead: `../save-cut/README.md`.

## Goal
A person opens いれかえ (Swap) on a real console with 3 or fewer members and no Bowser. Wanted: better than 1 in 100 tries, steps doable from presets or a New Game, camera steps wherever they matter.

## Where it stands
- **No Swap hit on a console yet.** Many tries were made on the first Moleville setup.
- **Best setup with a flash cart whose save file can be read on a PC:** 015 alone, mash B, read the file every 3 tries and repair near misses with a shop trade and a second Reset. **93 tries on average** at a 10 ms hand spread (70 of 70 whole rounds in Snes9x, 6,490 tries, nothing aimed). 57 at 5 ms, 141 at 20 ms. No separate check and no console try yet: [steps](steps-read-the-save-file.md).
- **Best setup without reading the file: 015 alone** with ONE timed B press and the old saves at the lowest box height, Moleville inn or Mario's Pad. 0.32 ms window, 29.26-29.58 ms after the game reads A. 1 in 111 measured (25 hits in 2,775 tries), 1 in 99 to 122 calculated. Mashing B gives about 1 in 210. With a loose jump and unequal heights it is 1 in 187 to 350.
- The aim is fine at anything from 30 to 45 ms between A and Reset. More than half of the tries are lost to the box height: 1 in 99 with equal heights, 1 in 690 without.
- **Wide windows have been hit by hand:** 1.9 ms on a flash cart (Dec 25), 2.5 ms on an original cartridge (Dec 26, under 10 tries), and 1.94 ms on the flash cart (Dec 27, 10 to 20 tries, misses evenly early and late, so the A to Reset rhythm is centered). See `console-record.md`.
- None of the by-hand Swap setups has had a disproof run.

## Next steps
1. A way to get the same box height every time.
2. A disproof run of 015 alone, both ways, from the written steps, best in BizHawk.
3. More tries on a real console.
4. Find out whether the save file can be copied off a flash cart, and put back, while the game sits on file select.

## Files
| File | Answers |
|---|---|
| `setups-compared.md` | All setups side by side: window, odds, label, disproof |
| `timing-and-practice.md` | When to press Reset, what each moment gives, music cue, practice page |
| `console-record.md` | What was done on real hardware, and open questions |
| `steps-015-alone.md` | 015 alone, one Reset, step by step |
| `steps-read-the-save-file.md` | 015 alone with the save file read in between, the best odds so far |
| `steps-new-game.md` | Setups from a New Game |
| `steps-015-over-012-proof.md` | The 1.9 ms proof setup, no Swap |
| `easy-marios-pad.md` | Mixed save from two New Games, no Swap, good for practising the rhythm |
| `dropped-setups.md` | 015 over 016 and the Tower route, with full steps |
