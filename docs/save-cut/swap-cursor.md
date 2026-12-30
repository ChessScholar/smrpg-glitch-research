# The endless Swap cursor: what each spot changes (JP 1.0)

Answers: what the cursor can write, which spots are known, what it costs, what is open.
Spots and presses are decimal, addresses hex.

## Basics
- いれかえ (Swap): X menu, last line of the top right box, under ちず (Map). On when flag $7062 bit 2 is set.
- With 3 or fewer members the cursor runs past the list. With 4 or more it stops.
- Spot S trades the byte at $3033 + S (up to $3132) and the 128-byte block at 7E:FA80 + 80h x S.
- Spot = Down presses + 3 when the first pick is the lowest member of 3 (Down x171 = spot 174).
- When the menu closes, 20 bytes from block + 10h go to 7F:F800 + 20 x (the number at block + 1). That number is not checked.
- Pick a spot in the left column after scrolling the right one, and any two spots can be traded. Then the party isn't touched.
- Holding Down doesn't repeat. Leave about 8 frames between presses. The hand vanishes once every 16 presses.
- The trade needs a real member as the first pick. A blank spot writes nothing.

## Spots with a known effect
| Spot | Effect | Label |
|---|---|---|
| 174, 175, 176 (Down x171, 172, 173) | Fixed tables. 174: gear 1-20 = 5F 05 62 05 63 05 66 05 70 05 7A 05 84 05 8F 05 99 05 A1 05. 175: gear 21-30 = FD 06 04 07 0B 07 0E 07 11 07 and items 1-10 = 16 07 25 07 2D 07 37 07 3D 07. 176: items 11-30 = 19 08 20 08 23 08 24 08 27 08 2A 08 2B 08 33 08 3D 08 43 08. Costs that member | Same in 125 saved states. Seen with buttons after real Resets |
| 5 | 3rd enemy of the last fight. Amanita (formation 57) = 17,152 coins, max FP 3 | FORCED |
| 14 | $3041, the high byte of the last fight's length. 6 after loading 015 or 016. Puts a fake member number in the party | see `worked-once.md`, 4 |
| 171 to 178 | Room object table 7E:3000, no limit check. A block put there stays until a load. Scripts that show objects then set story flags | used in the Factory route |
| 225 with 172, 228 with 178 | Moleville inn room only: opens the Keep, then the Factory | REAL, TOOL-ONLY |
| 224 with 226 | "a room change is waiting" = debug room 000 (worked in 0E0, 144, 14D, Moleville) | REAL, TOOL-ONLY |
| 226 | $3115, picks a room record at $6F69 + 24 x index, no limit | used in the TAS and the Tadpole Pond ending |
| 223, 224 | $3112, $3113, buttons allowed. 223 must hold FF when the menu closes | |
| 142 with 0, twice, with a trip to the world map in between | Bowser gets Mario's level, stats, moves and gear | `../dupes-and-party/attack-scarf.md` |
| 47, 235, 236 | nothing lasting | DEAD for flags, forced checks run |
Spots that hold map tiles or leftovers change with the room and the last fight. Read them in the exact room first.

## Extra flags set on the Factory route
$7070.7 and $7070.5 (wanted), and $7060.4 (Rose Town), $709A.3 (Keep), $708F.2 (Factory), $7070.6, $7071.0-2, $704B.7 to $704C.4, $7074.4 to $7075.1. Marrymore's scripts read some of them, so Marrymore may act oddly later.

## Open
- Spots 179-202 and 243-248 never swept. 171-202 land in 7E:3000-3FFF, 243-248 in I-RAM $3490-$36FF, and both are copied back when the menu closes.
- Other rooms' tile numbers could reach other flags.
- Three flags skip bosses inside the Factory (read in scripts, not named, not tested).
- One swap instead of two for the Factory, through a Booster Tower room that sets both flags (paper only).
- Number 229 as a fake member has $70DE's source byte (7E:09F0) as its weapon. DEAD so far: no block numbered 229 in 270 saved states and no weapon number fits.

