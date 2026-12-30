# Swap write-back. Finished Dec 24 2026. Headless Snes9x, JP 1.0 + US. All FORCED ($7062.2 poked, then buttons only).
Rule: spot S = block at 7E:FA80+80h*S. On menu close, 20 bytes at block+10h go to 7F:F800+20*(byte at block+1).
## Checked in code (US; JP addresses not listed)
- Spot formula, 128-byte swap, $3033+S byte swap ($3033-$3132), write-back with no id check: confirmed (C3:6393, 62EC, 72C8, 7346).
- NMI vector is 00:0008, IRQ 00:000C, both ROMs. Menu waits for one NMI after the write-back (C3:16C1 > 02F9). Menu sets 0008 to C3:00DF.
- Correction: X-menu copy is WRAM 7E:3000-3FFF <> 7F:5000 (not I-RAM), I-RAM $3490-36FF <> 7F:7440, 7E:2000-29FF <> 7F:D200 (out of range). The story-flag copy (40:2000 <> 7F:6000) is saved and restored around battles only, not by the menu.
- Stack is at 7E:1Fxx, so ids 104-255 (7E:0020-0BFF) cannot reach it.
- Enemies fill spots 3-10 (7E:FC00+80h*k). Menu blanks 3 and 4, so spot 5 = 3rd enemy of the last fight.
## Offline results (125 saved states, JP + US)
- Spots 174/175/176 hold ids 5/6/7 in EVERY state: a fixed table at 7E:3000. Same bytes JP and US.
  174 > equipment 1-20: 5F 05 62 05 63 05 66 05 70 05 7A 05 84 05 8F 05 99 05 A1 05 (Hammer x10, Megalixir, Max Mushroom, Crystalline, Lamb's Lure, Castle Key 1, Big Boo Flag...)
  175 > equipment 21-30 + items 1-10: FD 06 04 07 0B 07 0E 07 11 07 | 16 07 25 07 2D 07 37 07 3D 07
  176 > items 11-30: 19 08 20 08 23 08 24 08 27 08 2A 08 2B 08 33 08 3D 08 43 08 (War Fan, Sonic Cymbal, Fire Cape, Heal Shell...)
  Closing also puts the swapped member's block at 7E:3180-32FF, so that table is damaged (read at C0:999A; purpose unknown).
- Room leftovers add some, e.g. spot 204 id 5 (saves 1, 3, 9, 11, 12, 15), spot 207 id 7 (save 2).
- Last fight: id 8 (coins/FP/Frog Coins) only from Amanita in formation 57 (Buzzer, Buzzer, Amanita; packs 28, 29, 139): coins 0x4300 = 17,152, FP 0/3, junk key items, Frog Coins low byte = leftover.
- Id 102 only from Chained Kong in formations 211, 213, 378: 7E:0008 becomes 14 00 82 xx = TRB $00, BRL to 00:5C0D+xx, which is open bus. Expect a freeze, not control. Id 103 (Fautso) is never 3rd or later. No 102/103 in any saved state.
## Live results (JP + US unless said)
- Control: normal swap of two members changes nothing in 7F:F800-F8B4 (save 11).
- 174, 175, 176 land exactly as predicted. Party of 3: save 11 (all three spots), JP save 13 (174). Party of 2: save 2 (174, 176). Party of 1: save 0 (174). No other stat or item byte changed.
- The picked spot must be a real member (spots 0 to size-1). Picking a blank spot writes nothing.
- Screen dumps on saves 0, 2, 5, 6, 11, 13 all show ids 5/6/7 at 174/175/176.
- Equip screen sorts the new gear into the normal list. Level 3 Mario equipped the Super Hammer (spot 175) and it stayed after closing.
- Saved at the save block, power cycled, loaded: items, gear and stats identical (175 with Super Hammer JP + US, 174 JP, 176 US).
- Cost: the swapped member's slot takes the byte at $3033+spot. 175 and 176 gave a second Mario (his copy is written back last, so equip on the lower Mario). 174 gave Geno on save 2 and an invalid member (40 or 42) on saves 0, 11, 13.
- Last fight: after a real fight (JP save 13) spot 5 still held the 3rd enemy in the open swap screen.
  Amanita stats poked into that block: coins 130 > 17,152, FP 15/15 > 0/3, Frog Coins 13 > 0, key items junk.
  Chained Kong stats poked: 7E:0008 became 14 00 82 00, then the CPU looped at 5C:5C5C. Freeze, no control.
## Not tested
Battles with the swapped party, selling, using the misplaced items, Amanita or Chained Kong through a real fight, all three spots in one visit, an accurate core or console.
## Log entries
- FORCED (JP 1.0 + US, HUMAN once unlocked): early swap screen, party of 1-3, swap a member with spot 174, 175 or 176: closing the menu writes fixed gear and items over the bags (7F:F864 / F878 / F88C). Survives save + reload; Super Hammer equipped at level 3.
  Inputs, save 11: poke 40:3062 bit 2, X, Swap, Down, A, Right, Down x171/172/173 (8+ frames apart), A, B, B. Same bytes in all 125 saved states. Costs that party member. Files: glitch-research/swap-write-2026-12-24.
- FORCED (JP + US): spot 5 is the 3rd enemy of the last fight. Amanita (Buzzer, Buzzer, Amanita; formation 57) gives 17,152 coins, but max FP 3, Frog Coins 0 and junk key items. Enemy stats were poked, not fought.
  Spots 3-4 are blanked by the menu; ids 5, 6, 7 as 3rd enemy (Crook, Goomba, Piranha Plant) only write stat bytes over the bags.
- DEAD for code control (test + code, JP + US): id 102 reaches the every-frame jump at 7E:0008, but only Chained Kong gives it, and his bytes send the CPU to 5C:5C5C (freeze). Id 103 is never a 3rd or later enemy.
  Reopen if room memory in 7E:FA80-7F:7A7F ever holds id 102 or 103 at block + 1; not found in 125 saved states.
