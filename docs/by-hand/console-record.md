# What was tried by hand on real hardware (JP 1.0)

All tries by ChessScholar. No result here is 3 in a row yet, so each one counts as a single HUMAN hit.

| Date (UTC) | Hardware | Setup | Window | Result |
|---|---|---|---|---|
| Dec 25 2026 | FXPak flash cart, real console | 015 over 012 without the shop trade | none can pass | Slot 1 was erased at least once, so a hand-pressed Reset does cut a save on hardware |
| Dec 25 2026 | FXPak flash cart, real console | 015 over 012 with the trade (`steps-015-over-012-proof.md`) | 1.9 ms | **Hit:** slot 1 showed LV 5 with 2 stars, which only a mixed file can show |
| Dec 26 2026 | **Original cartridge**, nothing extra | Second Super Suit, Monstro Town (`../dupes-and-party/monstro-town.md`) | 2.5 ms | **Hit in under 10 tries.** First cut save on an original cartridge. Video: https://www.twitch.tv/videos/2969148626 (Reset at 0:46, two suits and two scarves at 1:22) |
| Dec 27 2026 | FXPak flash cart, real console | Kero Sewers over Moleville, 004 over 011 (`../early-warps/README.md`) | 1.94 ms | **Hit in 10 to 20 tries.** 2 empty slots, the rest evenly early and late. The emulator gave 1 in 17 |

**No Swap hit on a console yet, for any setup.**

## Unknown
- How many tries the Dec 25 hit took. The save file of that hit was never compared byte for byte with the emulator's.
- Whether a Reset damages the byte being written, and whether power-off acts the same as Reset.
- Whether Swap works on an original cartridge. The save cut itself does. A person's own saves need their own trade, and two of the bytes that count never show in a menu.
