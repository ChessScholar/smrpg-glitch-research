# Can the Swap cursor write story flags? No (Dec 25 2026)

DEAD by code on JP 1.0 + US. No emulator run. Addresses are US; the trade routine (JP C3:63B5) and the copy routines (C0:0930-0A00, same address) have the same bytes on JP.

## In short (as written for the log)
- DEAD (code, JP 1.0 + US): story flags through the Swap cursor. The trade writes S-CPU $3033 + spot in bank 00, which is I-RAM ($3036-$3132). The flags are at 40:3040 on, in BW-RAM. Same digits, different memory: $3062 is not $7062.
- DEAD (code + 270 saved states): the same through the flag copy at 7F:7000 (spots 235-236) and through a fake member's write-back. Every flag restore takes a fresh copy first; write-back only reaches 7F:F800-FFFF and 7E:0000-0BFF. Reopen if a restore (C0:0997) is ever reached without C0:094F just before it.

## 1. How far the cursor goes
- With 3 members the row stops at 255 (size - 4 = FF). Spot = row + 3 in the right column (C3:6393), so spots go up to 255: $3132. With 2 members or 1 the last row is 254 or 253.
- C3:630D sets the data bank to 00, then C3:6337-6342 trades the two bytes. The member number goes there and the displaced byte stays in the party list. Both are kept after closing, but only I-RAM changes.
- A save takes $3030, $3032 and $3033-$3037 from I-RAM. Nothing else in $3038-$3132 is saved.

## 2. Every write the screen makes, checked against the flags
| Write | Reaches | Flags? |
|---|---|---|
| List byte | I-RAM $3033-$3132 | No |
| 128-byte block | 7E:FA80-7F:7A7F | Only copies: flags at spots 235-236, object bits 229-232, box bits 248 |
| Menu row data ($3216 and $3219 + 36 x the byte at 7E:2A00 + spot) | at most $55F6 in bank 00 | No, the BW-RAM window starts at $6000 |
| Write-back by member number | 7F:F800-FFFF, 7E:0000-0BFF | No. 7F:FBF0 holds the flags of the last save image, but saving refills it (C0:0C1A) and loading refills it from the slot |

The flag copy is made by C0:094F (callers 0778, 07CB, 07FB) and put back by C0:0997 (callers 0782, 07D5, 0814). Each restore follows a copy in the same routine, so a traded block is overwritten before it could be used. The pause menu uses C0:096C and 09B4, which leave the flags out.

## World map, checked because it is the nearest thing to a warp
- $70DE is not $30DE. It comes from 7E:09F0 when a location is entered. Fake member 229 has 09F0 as its weapon byte.
- Useful values: 18 (Rose Way > L66), 26 (Booster Pass > L101), 39 or 45 (Land's End > L407).
- By code he can't wear them: the equip mask table (C3:77DC US, C3:7765 JP) has no limit, but gives 20 hex for 229. Troopa Shell (18) needs 01 and Hand Cannon (26) needs 08. 39 and 45 are not weapons.
- No block numbered 229 in 270 saved states. Not checked: an enemy numbered 229 as 3rd or later enemy.
- 7E:09E5 (where Mario stands on the map) is set again each time the map opens (C3:7DD9), so changing it earlier does nothing.

## 3. Damage on menu close
Same as before: most spots carry a block numbered 0, which is written over Mario. A second Mario in the last slot restores him. Not worth solving here, since no route remains.

## 4. Forced checks, if the DEAD label should have a test behind it
No candidate for a skip is left, so these two only try to break the ruling. Party of 3, Swap unlocked, one run each per ROM.
1. Swap the middle member with spot 47 (row 44). Expected: I-RAM $3062 = his number, 40:3062 unchanged. Wrong if 40:3062 changes.
2. Swap the middle member with spot 235 (row 232), close, win a fight. Expected: 40:3000-307F as in a control run without the swap. Wrong if his 128 bytes show up there.

## What is still open around the cursor
- Spots 171-202 put the member's 128 bytes into work RAM 7E:3000-3FFF, and spots 243-248 into I-RAM $3490-$36FF. The menu close copies both back, so they stay. What reads them in the field is unknown. The SA-1 stack starts at $37FF, so a normal depth would not reach $36FF.
- $3112 and $3113 (buttons allowed) are spots 223 and 224. A room load sets both back to FF.
