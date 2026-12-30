# Disproof check of the 58:12.6 credits TAS (JP 1.0), Dec 26 2026

Movie: SMRPG_JP_Credits_any_cartridge_58min.bk2, SHA-1 EFAD2BBC15ADE82A3AC98A11170DA42D99F0431B. Only the movie and the guide were used.
Clean copy of BizHawk 2.11.1 with a new config, core SubBSNESv115+. ROM SHA-1 A9CD97041C4F8ACF135D1FFB0A172748B5B976DE (good dump in the BizHawk list, internal sum fits).
Inside the movie: 210,620 frames, 12 Resets (45, 6820, 69026 at 10085, 70333, 93061 at 9109, 94176 at 8906, 121925 at 10097, 123036 at 8916, 124138 at 8915, 169854, 170962 at 10090, 172072 at 8915), last button on frame 179,045. No save state, save memory or cheat.

| Starting save memory | Result |
|---|---|
| blank (FF), movie file untouched | D at 209,900, 166 room changes |
| new random fill | same |
| four saves, all marked erased (first byte FF) | same |
| blank, console memory start value changed (Entropy None) | same |
| real saves in all 4 slots | FAILS: loads the slot 1 file, room 1D8 at frame 7,592 |
| real save in slot 1 only | FAILS: loads it, room 12D at frame 7,592 |
| real saves in slots 2, 3, 4 | FAILS: New Game starts, wrong from frame 50,802 at the latest, in an inn at 209,900 |
| real save in slot 2 only | FAILS: wrong from frame 59,523 at the latest |
| real save in slot 3 only | FAILS: wrong from frame 47,763 at the latest |
| real save in slot 4 only | FAILS: wrong from frame 47,763 at the latest |
| blank, FastPPU, FastDSP and FastCoprocessors off | FAILS: first scene 37 frames late, story stalls |

Seen, cause not proven: with a loadable save the title demo runs 2 to 5 frames later, so the Reset at 6,820 lands at another point of the demo fight.
Holding Up on frames 7,480 to 7,514 did not move Mario from slot 1 to New Game in time.
Not tested: console. The 61:02.7 credits movie and the Factory movies were not checked with real saves.
How the save memory was set: a copy of the movie with BizHawk's own "start from save memory" option (tools/anchor.py), inputs untouched. The Lua script only reads memory.
