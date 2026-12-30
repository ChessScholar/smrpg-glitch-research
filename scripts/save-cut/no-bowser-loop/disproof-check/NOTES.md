# Disproof check of the flower loop, stopped early (Dec 25 2026)

The max FP flower idea was dropped, so this is unfinished. **On JP 1.0 the claim held. US was not run.**
Private copy `smrpg-hunt-flowercheck`, own save folder, start card loaded from a file, 1 emulator (BizHawk SubBSNES).

## Confirmed, JP 1.0
- One run from power-on, 4 laps in a row, a reset in each at instruction 9305, 9500, 9800, 10075. No save states, no memory writes. Max FP 11, 12, 13, 14, 15, sum correct and box back each time. Log: `jp_chain.txt`.
- Slots 1 and 3 were saved again at the inn before each lap, as the recipe says. The first tests used only the preset's own bytes for slot 1 in lap 1.
- Window: 9300-10081, 782 in a row (both ends exact, every 13th in between tested). 1.95 ms calculated from slow memory speed, 52 clocks per byte plus refresh.
- Slot 1 after a boot: 9251 old file; 9252-9299 empty; 9300-10081 hit; 10082-11166 empty; 11167 on, whole new file. Booted at each edge.
- Correction: "empty" on the early side is only 48 instructions, 0.12 ms, not 0.45 ms. Before that the first bytes are equal in both files, so the old file survives. The late side is 1085, 2.7 ms, as noted.
- Three more jumps under the box in the same visit gave nothing.
- Code, JP and US: max FP is capped at 99 (C0:C4C5). At 99 the flower adds 0, so the shop trade would no longer fix the sum (worked out, not run).
- The Flower Jar in save 001 sells for 300 coins. Selling it before the loop pays for the laps.

## Not checked
- US: nothing.
- JP: 3 separate runs from power-on (it was 1 run with 4 laps).
- Control: walking back to the box after a normal save with no reset. The box bit stayed off in the save at Mario's Pad, but the box itself was not tried again.
- Start file: slot 1 is byte for byte the preset 001 (LV1, 6 EXP). Not traced back to a new game.
- More than 4 laps, a person, a console.
