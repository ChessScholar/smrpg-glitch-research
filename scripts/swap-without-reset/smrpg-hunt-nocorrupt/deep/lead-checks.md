# Lead checks: checks of the leads in geno.md and fightout.md (JP 1.0, code reading only)
Dec 25 2026. No emulator started. DEAD = killed by the code, OPEN = not killed, needs a test.
None of the six leads gives Swap, a story flag or a party change.

## geno-1, climbing out of the pit in room 401: DEAD
- Event 1819 is used up on arrival. Pipe event 3125 drops Mario on the trampoline at (29,35), event 1582 -> 65 (1E0D65) moves him one step onto (29,37), which is the trigger cell of 1819. It sets $7043.0 at 1F53D5, and every later run ends at 1F53D1. $7043 is cleared only by a room change (C0:0B0D).
- Starting any script in slot 0 clears $3113 (C0:B8DF), so all buttons are off. geno.md says 1819 has no button lock, that is wrong. A jump over the cell falls straight down, 28 units from the trampoline centre (contact needs 23 or less, C9:C89D-C922).
- Heights: chest (28,31) is at 3*16+8 = 56 px (C0:8E30-8E3C, bit 7 of the y byte), so its top is 72 to 76, not 64 to 68. Highest jump from the trampoline is 22 + 45.5 = 67.5. No height leniency (C9:C93F-C94E).
- Straight to the 64 px ledge: 145 units at 4 per frame (running, C0:15F8-1638) = 36 frames. Mario is above 64 px only on frames 10 to 17.

## geno-2, geno-3, geno-4, reaching the pipe in room 301: OPEN, but useless
The pipe leads only to the pit above. Log line 11 already has the pipe reached with a forced star.
- geno-2: movement script 2 (21080A) leaves the Boo solid for about 64 frames (C9:C809-C821, CAC6-CAD5). The pad is dead for about 9 of them (C0:3915, 383A-384B). 176 + 45.5 = 221.5, the pillar is 224, a Boo top is 28 to 44 px above Mario. Not killed.
- geno-3: touch is refused in the fade-in (C9:CCCE) and not asked again on the same object (C9:8630-86BF, C9F3-CA0D). Not killed. Hard part: meeting a Boo in the air above the block.
- geno-4: a room change stops a timer only if bit 40h of its byte is set (C0:BB28-BB3F). The star uses op 44, which does not set it. The timer also counts during scripts (C0:BBCC-BBDF). When it reaches 0 the end event waits until no script runs (C0:BBE6-BC01), so it fires as soon as Mario has control. By distance the route 59 -> 58 -> 57 -> 301 costs at least 490 of the 600 frames before the three pipe entries and fades. Probably too slow.

## fightout-1, running from the beanstalk guard: OPEN (reads right in every step)
- 20A3D1 fight pack 92, 20A3D5 sets 704A.2, 20A3D7 calls 1011. Ran (7040.1) -> 1EAF73, 704A.2 set -> 1EAF9D clears it and returns. Then 20A3ED / 20A3FA remove the guard in room 379 / 380 for good and show the vine.
- Formations 184, 185, 186 have run value 1. Table C2:2494 = 80, 50, 20, 0, so 50 percent (C2:226F-2288). Ran = 2 at C2:5115-511F.
- Gain: two fights skipped. The guard is gone after a win too, so no new place opens.

## fightout-2, losing in the portrait room: OPEN (reads right in every step)
- Events 1332-1337 all go fight pack 46, 71, jump to 1EE146. 1EE146-1EE19E has no test of 7040 and no FB command. The field side (C0:0772-07B3, 3D55-3D5D) has none either.
- Lost = 1 (C2:4D89-4D93). KO'd members come back with 1 HP (C2:9294-929C).
- Pack 46 (formations 92, 93, 94) can't be run from (value 3).
- Gain: a loss without Game Over. No use found.

## Corrections
1. Confirmed. C2:9250-9256 restores $3032/$3034 before C2:9259 / 925D.
2. Confirmed. C0:034B -> 0C4E, C0:035C -> 0D31.
3 and 13. Confirmed. C2:A01E -> A0FD -> DC3C-DD76, writes only $4F, $70-8E, $0810-0834, 7F:F800+x.
4. Confirmed: 13 real moves (C3:A7CB and C1BF are false matches). The save move 4C16 goes to slot * 800h = 40:0000-1FFF, so it does not touch 40:3000-30FF either.
5. Confirmed. C0:9620 and C0:3CAA.
6. Confirmed. C0:096C-0990, 09B4-09D8.
7. Confirmed. C2:0054-0063 does nothing.
8. Confirmed. C0:4184-4194.
9. Confirmed. Room 468: objects 15h-24h are the 16 balls, all with event 3363.
10. Confirmed. List at 40:3D00, 2 bytes each (C0:6E27-6E39), the 65th entry is 40:3D80.
11. Confirmed. C3:A7C9 is STA $405400, the real move is at C3:A7D6.
12. Half checked. A byte search of the whole ROM finds one long access to 40:3062, the read at C3:157B. The coverage numbers were not checked.
14. Wrong in effect. The objects are solid, but the heights in geno.md are wrong and the pit stays sealed.
15. Confirmed. C9:8143-8148.
16. Confirmed. C0:4597-45AE.
17. Confirmed. Event 32 = jump to 3072.
18. Spot 37 -> event 3861 -> room 137 confirmed. The shift of the name list was not checked.
19. Confirmed. C2:4D89 lost = 1, C2:5115 ran = 2, C2:50D8 won = 0.
20. Confirmed. Condition 0B compares the turn counter 7E:FA00 (C2:B056), 0C is the variable test (C2:B067).
21. Not checked.
22. Confirmed as far as read: 3AE884 calls 237, 3AE907 calls 236, no event or enemy uses pack 215. Not checked that both lines belong to battle event 82.
