# What a never-used save slot holds on an original cartridge (JP 1.0)
Web research, Dec 25 2026. No hardware or emulator run here.

## Answer
UNKNOWN for Super Mario RPG. All FF is unlikely. The closest real reading found shows a jumble with no FF in it.
The 13:51.9 credits TAS needs about 940 bytes in each of two slots to be FF (after cuts 455 and 452). One wrong byte changes the sum, so the movie as it stands fails.

## Measured on real hardware
| What | Result | Source |
|---|---|---|
| Save memory on board SHVC-1L5B-20, 32 KB (same board family as SMRPG) | First 32 bytes: C0 A6 80 20 6B 0F 85 11 54 22 17 80 8A 82 30 31 03 24 46 09 C1 34 07 00 2E C0 8C 37 A8 00 97 19. No FF, a third of the bits on | Photo in https://github.com/absindx/SNES-TestRoms (SA1BackupUtility) |
| NES and Famicom console RAM (not save memory) | Varies: mostly FF, mostly one other value, or 00 FF stripes | https://archive.nes.science/nesdev-forums/f3/t13334.xhtml |
| Eight modern SRAM chips (IS61LV25616AL) | About 75% of bits on, no all-FF chip reported | Holcomb, Burleson, Fu, "Power-up SRAM state as an identifying fingerprint" |
| Super Famicom cart (Monster Maker 3) with the battery out | Save lasted 13 to 14 minutes, then gone | https://gamers-high.seesaa.net/article/105231799.html |

Weak point of the first row: the author does not say what was in the chip before or whether a battery was fitted. It looks like power-on noise, but old game data is not ruled out.
General statements: a chip maker says the data at power-up is random and can't be predicted (https://community.infineon.com/t5/Knowledge-Base-Articles/Initial-data-at-power-up-for-the-SRAMs/ta-p/259005). Pan Docs says Game Boy save memory usually starts as random garbage (https://gbdev.io/pandocs/Power_Up_Sequence.html). Glitch City Wiki says "a good chance it will be 0xFF" for Game Boy, with no measurement (https://glitchcity.wiki/wiki/SRAM_glitch).

## The board
- JP board SHVC-1L5B-02: ROM, 256 kbit (32 KB) save chip, SA-1, battery controller MM1026AF (https://snescentral.com/article.php?id=0049, https://snescentral.com/pcbboards.php?chip=SHVC-1L5B-02).
- Save chip: probably Sharp LH52256 type. nocash's notes list LH52A64N or LH52256ANZ for this position, and only the second is 256 kbit. The marking on an SMRPG board was not read (photo did not load).
- Battery: CR2032 according to nocash's SA-1 board list.
- MM1026 watches the voltage only. Below 4.2 V or 3.5 V (depends on the version) it blocks the save chip and switches to the battery (https://www.mikrocontroller.net/attachment/370747/MM1026AD_to_MM1245CF.pdf).

## Who writes to it first
- Game: at boot a slot that fails the checksum gets FF in its first byte only (project notes, code). The rest stays. So a jumbled slot and an all-FF slot both show as empty.
- Factory: no information found on whether Nintendo tested or filled the chip.

## Reset during a save
- Measured (absindx, SA1RebootTest, SHVC-1L5B-20): the Reset button does restart the SA-1.
- Wiring (nocash): button, lockout chip, PPU2, then CPU and cartridge. SA-1 pin 120 gets it. Nothing there waits for the end of a frame, so a save can be cut anywhere (inferred).
- nocash lists the save memory write-enable registers as 00 (locked) after reset.
- The voltage stays up during Reset, so the battery controller does nothing. Power-off is a different path and may cut differently.
- Can the byte being written be damaged? Not found. At most about 15% of Resets can land in a write (calculated: 8 of 52 clocks per byte). It would hit that one byte.
- The by-hand hit on Dec 25 was a real console with a flash cart, which copies the SA-1. It doesn't prove the original cartridge.

## Home test
Needs a USB cartridge reader. SN Operator lists SA-1 games and Super Famicom cartridges (https://www.epilogue.co/support/hardware/snes-cartridges); SMRPG is not named there.
1. Best cartridge: a Japanese SMRPG whose battery is dead. It has no saves to lose.
2. Leave it out of everything for an hour. Back up the save to a file. Never use restore or write.
3. Wait another hour, back up again under a new name.
4. Slots start at 0000, 0800, 1000, 1800 in the file. All FF in both files = the blank-slot TAS can work on that cartridge. Anything else = it can't as it stands.
Your own cartridge can be read the same way without harm, but a slot used by an earlier owner keeps its old bytes, so a non-FF result there proves nothing. One cartridge also doesn't speak for all.

## Not found / not read
No dump of a never-used SMRPG slot in web searches (English and Japanese), nesdev, TASVideos pages that opened, GitHub test ROMs. Not readable: TASVideos topics 18645, 20494, 21989 (site blocks them), nesdev topic 10314, GameFAQs answer 520684, absindx issue 2.

## Short version
- UNKNOWN, needs hardware (JP 1.0): what a never-used slot holds on an original cartridge. Closest real reading: 32 bytes of save memory on the same board family (SHVC-1L5B-20, absindx SA1BackupUtility photo), a jumble with no FF; its history is not stated. All FF is unlikely, so treat the 6:04 Factory TAS, the 13:51.9 credits TAS and Swap from 001 over a blank slot as emulator and flash cart only.
- Reset on a real SA-1 cartridge (absindx SA1RebootTest, SHVC-1L5B-20): the button does restart the SA-1. Whether the byte being written gets damaged: not found. Tricks that only use slots filled by normal saves don't depend on blank contents.
