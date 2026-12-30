# Original cartridge, flash cart, blank slots (JP)

Web research and code reading, plus hits on real hardware by ChessScholar. State of Dec 27 2026. 

| Question | Answer |
|---|---|
| Does a Reset during a save work on an original cartridge? | **Yes, once.** Dec 26 2026, original cartridge and console, Monstro Town dupe, under 10 tries (HUMAN, 1 hit) |
| Swap on an original cartridge? | likely possible, not proven. No Swap hit on any console yet |
| What does a never-used slot hold on an original cartridge? | **UNKNOWN.** All FF is unlikely. Closest real reading (same board family): 32 jumbled bytes, no FF. So every "blank slot" trick counts as emulator and flash cart only |
| And on the FXPak? | FF when no .srm exists (read in its code, not tested on hardware) |
| Does a Reset damage the byte being written? | not found. At most about 15% of Resets can land in a write (calculated) |
| Reset methods | console Reset works. L+R+Start+Select is DEAD for cutting a save. Holding Reset about 1 s, or two presses within 0.23 s, saves the slots and opens the FXPak menu (its code) |
| Will a perfect gap hit every time? | No, about 1 in 52 for Swap (calculated): the game reads A only once per frame |
| Emulator timing | A Reset 1 byte early or late gives an empty slot in Snes9x too; the console hits fit the BizHawk odds (1 in 17 measured, 10 to 20 tries by hand) |

## Open
- Read a dead-battery Japanese cartridge twice, an hour apart, with a USB reader; never write to it. Not done yet.
- Can the .srm be copied off the flash cart between two Resets?

## Files
- `blank-saves-on-original-carts.md`: all sources, board, home test
- Console tries: `../by-hand/console-record.md`

