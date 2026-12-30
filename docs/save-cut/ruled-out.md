# Ruled out for Swap with a cut save (JP 1.0), and what would reopen it

Answers: has this idea been killed, how, and when is it worth another look.
"Code" = read in the ROM. "Tested" = run in an emulator. Addresses are JP unless marked.

## The window itself
| Idea | Why it is DEAD | Reopen if |
|---|---|---|
| One Reset with a window wider than 0.32 ms (125 stopping points, 3C7-443), for the saves we have | Code + one timing run. Event 1331 itself changes bytes 3C2, 3C6, 443 and 452. That splits the 144 points from 3C3 to 452 into 4 + 125 + 15, each needing a different total. 015 alone already has all 125 | an after-Bowser file without Bowser in the party is found, or a write to $7062 through a computed pointer in banks C1-C3 (not fully ruled out) |
| A first Reset wider than 0.37 ms (144 points) | Code. The copy always runs front to back, so some save must stop between the party size and the Swap flag, however many Resets are used | same as above |
| Slowing the copy down | Code + measured. The SNES CPU does it with one block move, interrupts off, already at the slowest speed. The save menu always runs one HDMA channel. All 8 would give 0.48 to 0.55 ms (calculated), no way found | something else can switch on HDMA channels inside the save menu |
| L+R+Start+Select instead of the Reset button | Code + tested. It is only checked in the frame interrupt (C0:6A5E), which is off until the copy ends (C3:5059). 9 start frames, held 1 and 20 frames: always the whole old or whole new file | never found a reason |

## Blank slots and two Resets
| Idea | Why it is DEAD | Reopen if |
|---|---|---|
| Never-used slot by hand, one Reset | Calculated. One exact instruction, about 2.5 microseconds, and only 2 of 64 jump timings fit. Cuts before 3D4 would need the total changed by about 30,000 | a slot content with a much wider run of fitting points is found |
| Never-used slot by hand, two Resets | Calculated. The first landing is 37 points (0.092 ms) with no sign on screen, and any Reset after 452 uses the slot up | the player can read the save file between tries, or something on screen shows where the first Reset landed |
| Two Resets, 015 over 016, "blind" | Calculated. 9 to 14 possible totals after the first Reset, a miss looks like a hit, about 10 times worse than one Reset. **Not dead with the file read in between: `worked-once.md`** | see `worked-once.md` |
| Cuts before 3D4 with files from different save boxes | Tested (FORCED). Selling items fixes the total, but Mario loads off the map and is frozen | both files are saved at one box |
| Leftovers in memory after a Reset outside the copy | Tested. Memory filled with 00, FF, random; 19 presets; 60 random moves: same play. Only $7120-$71FF and object bits 678-69B keep junk, nothing uses them | a script using those is found |
| A broken slot through Game Over + Continue | Code. C3:7AD5 checks the total first | |
| Save menu cursor starting outside slots 1-4 | Code. 07FE of 4 or more is set to FF (C3:4C99), cursor zeroed (C3:7321) | |

## Getting Bowser out, or the flag without him
| Idea | Why it is DEAD | Reopen if |
|---|---|---|
| Event 1331 setting Swap but not adding Bowser | Code. Commands 48, 49, 50 are: set $7062.2, set $7053.6, join. No wait or check between them, the join can't fail | |
| A script that takes Bowser out | Code, all 4,096 event scripts. Command 36 removes only Peach (720, 3598). No direct write found | a new write to $3033-$3037 is found |
| Party below 4 after the Tower | Code. The size never drops on a load | |
| A party reset that keeps the Swap flag | Code. The Mario-only reset (C0:0ABC) is always followed by clearing $7000-$70FF (C0:BC26). Game Over loads party and flags together. Tested once: Game Over with no save, then New Game: flag 00, Mario alone | |
| Any other script setting $7062.2 | Code. Only 1331. Set-flag-by-number needs number 274; the 7 events that do it reach 34-36, 288-291, 296 to about 430, 1-256, 511-518, 4-259, 24-29 | |
| Object-shown bits reaching $7062.2 | Code + table. Needed 6674, highest 3074. Only a table changed by the Swap screen gets there | |
| The flag turning on by itself in a mixed file | NOT FOUND in 418,297 frames of random play in 227 mixed files (FORCED) | long play in one file was not covered |

## The endless cursor
| Idea | Why it is DEAD | Reopen if |
|---|---|---|
| Cursor past the end with 4, 5 or 6 members | Code + FORCED test. It stops at the end of the list | |
| Endless cursor from a stale party size | Code. Clamp at C3:632C, $0925 written on every opening | |
| Swap cursor writing story flags directly | Code, and forced checks of spots 47 and 235 run Dec 25: no lasting flag changed. The trade writes I-RAM $3062, the flag is at 40:3062 | a restore at C0:0997 is reached without C0:094F just before it |
| Running our own code with number 102 or 103 | FORCED test + code: freeze only (5C:5C5C, or 7F:F760) | a block with number 102 or 103 at +1 is found in room memory (none in 125 saved states) |

## By-hand ideas
| Idea | Why it is DEAD | Reopen if |
|---|---|---|
| Same jump height by holding B through the load | Tested. The press must be new | |
| Same height by short hops, X menu first, save menu first, held buttons | Tested at the Moleville inn. All 42 save boxes use event 80 and movement 120 | |
| Same box height by B early in a door fade, held directions while loading, or a higher or lower floor under the box (Dec 27) | Tried without success, details not written up. All height numbers: `../camera-and-box/box-height.md` | |
| Save box at Melody Bay (room 74) | Tested. Camera is easy but heights repeat less: about 1 in 360 (calculated) | |
| Save menus without a box | Scripts 2078 (Monstro Town, after Bowser), 3090 (debug room), 2561 (no home found): none reachable before Bowser | |
| A different place name on file select at the Moleville inn | Code. Events 1644 and 1649 set it again on the way in | |
| One level more in one of the two saves | FORCED. Byte 0C8 changes in some fights (3F to 03) and breaks the total unseen | |
| Monstro Town as a wider Swap save | Calculated, presets 000-015: at most 0.08 ms | |
| Peach joining twice at Marrymore by a wide window | FORCED test. Cuts 458 and 573 can't get back into the chapel; usable about 3C3-43C | |

