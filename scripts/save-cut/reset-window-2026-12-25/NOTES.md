# Can the Reset window for Swap without Bowser be made wider? (JP 1.0, Dec 25 2026)

**No. 0.32 ms (125 cuts) is the most one Reset can get, and the 015-alone corner setup already has it. 0.37 ms (144 cuts) is the most for a first Reset that ignores the checksum.**
Mostly code reading, one BizHawk SubBSNES run for timing (buttons only). US not looked at. No console test.

## Why 125 and not 144
Card used: corner-routine-015-alone/card_ON.bin. Between file bytes 3C2 and 452 the save before Bowser and the save after him differ in four bytes only, all written by event 1331, where he joins:

| Byte | What | Before | After |
|---|---|---|---|
| 3C2 | party size | 3 | 4 |
| 3C6 | 4th member | 00 | 02 (Bowser) |
| 443 | $7053.6 (set only by 1331, one command after the Swap bit) and $7053.7 (1329 or 1364) | 0F | CF |
| 452 | $7062.2, the Swap bit | 01 | 05 |

So the 144 cuts fall into groups of 4 (3C3-3C6), 125 (3C7-443) and 15 (444-452). Each group needs a different checksum, so one pair of saves can fit only one group. $7053.6 can't be set before Bowser joins, so byte 443 always differs.

## Why a cut in there can't be avoided
The copy always runs front to back. Each later save over the slot replaces everything up to its own cut. For the party size to be new and the Swap bit old, some save must stop between the two, however many Resets are used. The only way out would be an after-Bowser file without Bowser, and none was found (angles 2 to 4).

## 1. Copy speed: DEAD
- Ruled out if: the SNES CPU does the copy with interrupts off and the menu's HDMA is fixed. All three hold.
- C3:4C16, one MVN, work RAM 7F:F800 to 40:slot, run from ROM. 52 clocks a byte, slow ROM speed ($420D is only ever set to 0, C0:00C0), so it is already at the slowest setting.
- Measured (m1.lua, one run, Moleville inn): interrupt flag I = 1 at the MVN, $4200 = 01, no SA-1 message during the copy. Byte 3C2 to byte 452 = 7,936 clocks = 0.3695 ms.
- HDMA is the only thing that can take time. The save menu writes $420C = 00 and then 80 itself, so one channel, whatever the room did (m2.lua; the menu loads fixed values).
- Even all 8 channels at 4 bytes a line would give only 0.48 ms for 144 cuts (0.55 with a reload every line). Calculated, no way found to get there.
- SA-1: public docs say it is the SA-1 that waits when both want save RAM or ROM, not the SNES CPU (https://wiki.superfamicom.org/sa-1). Not measured on a console.

## 2. Scripts or code that take Bowser out: DEAD
- Command 36 removes only Peach (events 720, 3598). The leave code (C0:B6A7) does nothing if the member is absent.
- 3090 adds all four others, it removes nobody.
- Direct writes to the party list (not looked at before): load (C0:0C60), join, leave, swap screen (C3:63BC), a test party of all five (C2:DDBC), a battle test party put back afterwards (C2:9242 to 9256), and "Mario only" (C0:0ABC).
- "Mario only" is called from two start-up jobs (C0:81BC, C0:81CD). Both then clear all of $7000-$70FF (C0:BC26), so the Swap bit goes with it. A new game after an after-Bowser file therefore starts without Swap.
- Game Over (C3:7AD5) loads the whole slot, party and flags together.

## 3. Event 1331: DEAD
Commands 48, 49, 50 are: set $7062.2, set $7053.6, join Bowser. No wait, dialogue or branch between them. The join (C0:B5B6) has no check for size, a full party or a copy, so it can't fail.

## 4. Other ways to set $7062.2: DEAD where checked
- Set-flag-by-number needs number 274. The two events not fully traced before: 3210 and 3369 start from a one-byte value, so they reach 256 and 259 at most. 1553 sets only 34-36, 3074 only 288-291, 3348 511-518, 3085 296 and up, 3375 24-29, 3318 only clears.
- Object-shown bits: $7062.2 would be number 6674. The room table (7E:3000) ends at 3336 and the highest bit any event command reaches is 3074. Only a changed table gets there, which needs the swap screen.
- No code found that writes 40:3062 by a fixed address. Not covered: every possible write through a computed pointer in bank C1-C3 code.

## 5. Other writes to a slot: DEAD
Save RAM is unlocked in 6 places, all in C3. Only the MVN writes a whole slot. The others write byte 0 (FF on a failed check) or bytes 7FE/7FF of slot 1, and 7FE of slot 2. No erase or copy routine was found.

## In short (as written for the log)
- DEAD (JP 1.0, code + one timing run): a Reset window wider than 0.32 ms (125 cuts, 3C7-443) for Swap without Bowser with one Reset. Event 1331 itself changes bytes 3C6, 443 ($7053.6) and 452, which splits the 144 cuts into 4 + 125 + 15 with different checksums. Preset 015 alone already has all 125. TOOL-ONLY or HUMAN label of that setup unchanged.
  0.37 ms (144 cuts, measured 7,936 clocks) stays the cap for a first Reset that ignores the checksum. Files: glitch-research/reset-window-2026-12-25.
- DEAD (JP 1.0, code + measured): slowing the save copy. SNES CPU MVN at C3:4C16, interrupts off, the save menu always runs one HDMA channel. All 8 channels would give at most about 0.5 ms (calculated), no way found.
- DEAD (JP 1.0, code): a party reset that keeps the Swap bit. The Mario-only reset (C0:0ABC) is always followed by clearing $7000-$70FF (C0:BC26); Game Over loads party and flags together; no code found that removes Bowser.
- DEAD (JP 1.0, code): events 3210 and 3369 setting $7062.2 by number. Their number comes from one byte, so 256 and 259 at most, 274 needed. Closes the "not fully traced" note.
- DEAD (JP 1.0, code + table read from a state): object-shown bits reaching $7062.2 in normal play. Highest 3074, needed 6674.
