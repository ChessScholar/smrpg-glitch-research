# fightout: numbers carried out of fights into the field (JP 1.0, code reading only)
Started Dec 25 2026. Labels: DEAD / IDEA / NOT FOUND. No emulator.

## Ideas written down before reading
1. HP write-back at the end of a fight uses the battler's id byte. An enemy that copies/eats a member (Belome) could leave a monster id there -> 7F:F800 + 14h*id.
2. EXP / level-up loops use the member id through a table with no limit (known for id 5+). Does anything in a normal fight give id 5+?
3. The 16-byte counter block 7E:E010: a monster script variable command (7EE000 + n) with n > 15 or a counter used as an index.
4. Fight ends twice on one frame (win + flee, or script end + win): rewards from a stale enemy/item queue, or result bits in $7040 with two meanings.
5. Silly: item slot number kept from an earlier menu ($072C) used after the bag changed: write past the bag (7F:F882 + FF).
6. Silly: pack number $700E left over from another script (FFFF = hidden party of Mario/Peach/Mallow) and that party's stats written back over the real members, incl. level-up of a member who never joined.
7. Save image 7F:F800-FFFF as a back door: a write past the stats lands on image $7062 (offset 452h). Is the image ever unpacked to live flags without a fresh copy from the save?
8. Level-up: EXP/level table index past 30, move-learn table index, star EXP index 7E:004C, bonus choice index.
9. Battle script command that adds items / removes / sets HP with an index from the script.
10. Fight started by a script with no enemies/only allies; the 20 fights that never ended.

## Read so far
- End of fight (C2:9261): called from 4 endings: C2:273A (animation script "end won"), 4D80 (ran, $7040=1), 50CF (won, 0), 510C (lost, 2). Special pack FFFF ($0B64) skips it.
- Write-back C2:927F-92C3: only the 3 ally slots (table C2:0127 = FA80 FB00 FB80), destination = 7F:F800 + table C2:9740[id byte +01]. The table value is cut to ONE BYTE (AND 00FF at C2:92AC), so a wrong id can never go past 7F:F912. DEAD for image $7062 (7F:FC52), whatever the id.
- Hidden: table C2:9740 has only 5-6 real entries, id 5 = 64, then code bytes 13 13 24...
- Coins C2:9303-9318: cap 999, doubled once if an ally wears 58h. No index.
- Counters C2:9124 / 9261: fixed 16 bytes.
- EXP/level (C2:DC3C-DD76, screens DD88-E556): members come from I-RAM $3032/$3033 through table C2:DD77 (known). Level stops at 30: EXP cap 9,999 and the 30th threshold is 12,805. Bonus choice limited 0-2 (C2:E234-E24C). Learn table read by level*5+member, FF = nothing, byte 0-1Ah.
- Item prize (C2:BB79-BB8F): search of 30 slots, "full" drops it. DEAD.
- Monster script variables: commands E6/E7/E8 (C2:A4F9, A545, A59A) index 7E:E000 with the raw script byte, no check. All 256 monster scripts (fightout_ai.py) only use 0-0F, so the counter block E010 is never hit. DEAD.
- Item used in a fight: C2:BDF7-BE14 erases 7F:F882 + $072C. $072C comes from C1:5EB1-5EE5 = table 7090[row], filled at C1:65E2 with the bag slot 0-1Dh (loop stops at 1Eh, C1:65E8), and the row must be below the item count (C1:5FBA). DEAD.
- Struct byte +01 (member / monster id) is written only at C2:93A7 (enemy load from the formation) and C2:966A (allies from $3033). Enemy call-in C2:6964-69BA writes only enemy slots (table C2:012D). So Belome, Sheep, eaten members never change an ally id. Idea 1 DEAD.
- Eaten / removed ally = state 80h: the write-back skips him (C2:9292), so nothing is written.
- Old FF-style EXP code C2:4E8A-5079 (states 9-0D) with 999,999 cap: only reached from inside itself. Dead code.
- F9 script EXIT BATTLE (EC) -> $072A = 9 -> C2:2735: write-back, result 0, no EXP (FA02 stays 0).
- Field side: C0:0772 (fight) parks 40:2000-343F, 40:3D80-3DBF, 7E:3000-3FFF, I-RAM 3490-36FF, 7E:2000-29FF in 7F and puts all back at C0:0997.
- Image 7F:F800-FFFF -> live flags only at C0:0D31 (load) and party etc. at C0:0C4E. (callers to check)

## New idea A (found while reading): star kills use a cached member list
C2:DC3C-DD76: when 7E:0810 is not 0 the code SKIPS rebuilding the member offsets and trusts 7E:0820-0828 (16-bit offsets added to 7F:F800) and 7E:0830 (count).
Nothing limits them. EXP add at C2:DD61 = STA $7FF80A,X: with a 16-bit X the address runs on into bank 80 (80:0000-80:F809), which mirrors work RAM, I-RAM and the BW-RAM window.
Question: can anything write 7E:0810-0830 between picking up the star and touching an enemy?
- Idea A DEAD: the star list 7E:0820/0830 is rebuilt at every star pickup (event 3072 op 32 and 1735 op 13: FD64 -> C0:48F4 -> C0:07E2 zeroes $0810 -> C2:DC71 builds from $3033 through C2:DD77). A fight rebuilds it too (C2:8EAF). Only real offsets can be in it. $4C = object byte & 0F; table F9:AF17 has 10 entries, 10-15 read 0. A star swap = the known Ability Swap.
- Save image -> live flags: only C0:034B (JSR 0C4E) and C0:035C (JSR 0D31), reached from C0:02D2 (after Game Over screen, module 0Ah C0:0883) and C0:02DC (after file select) when $5F is not 0. Both screens copy the full 800h slot first (C3:4D1A load, C3:7AD5 game over; read again in snapshot.md too). No path in C0 from fight end C0:0772-0785 to them without a fresh copy. DEAD.
- Animation walk (fightout_walk.py, reuses smrpg-hunt-bd walkbd.py on JP): item commands BC only at 35E698/E69B, 35E9B6/E9B9, 35E9FB (Mystery Egg / Lamb's Lure / Jewel swaps, constants); BD 1x (3AA757 Croco 1); BE coins 2x (35E00C +1, 35E012 +5).
- Stores from animation scripts to fixed addresses (fightout_mem.py): saved counter block E010-E014, E018, E01B-E01F. E01C-E01F = 32 "scene step" bits, kept through fights AND written to the save (F8C9-F8CC). Idea B: old bits from an earlier fight make a scene wait end early. DEAD: every battle event that uses them (0-36, 42-100, 101) starts by clearing all four bytes (calls 3A:7531, list from fightout_sem.py).
- Idea C (new, formation pick): op 49 copies $70A7 to $4A (C0:45DF) and C2:90DB-90E2 does JMP (C2:90E5,X) with only 3 entries and no limit; a 3 would jump to C2:B0A5. $70A7 = thread byte 0E = object byte 58 bits 7-6 (C9:CE2A) = roll 0-27h / 28-4Fh / 50h+ -> 0,1,2 (C0:8E72-8E90), or byte 54 for chest-type objects (C9:CE19), or 0 for room scripts (C0:B946). fightout_4a.py: all 30 events that reach op 49 are used by engage type 0 or enemies only, never by a chest object, and no script sets $70A7 before op 49 in the same event chain. Byte 58 other writers (C0:CAD8, CB22, D0C9, C9:CDDD, E4CF) keep bits 7-6. DEAD.
- Battle scenes 48/49/21 set bit 80h (empty) on ally structs FA80/FB00/FB80 and clear it later (3AD055/3AD073, 3AD23B/3AD2D4, 3AC2B0/3AC335).
- The write-back copies all 14h bytes +10..+23 of each ally struct (MVN C2:92BF, length 13h). So every battle write to +10..+23 of an ally is permanent. Writers found (long STA scan of C1-C2 + animation walk): HP +11/+12 only, plus C2:C074-C0AD (adds item bytes 9-0Dh to speed/attack/defense/magic, 8-bit, NO cap) = item effect 3 in table C2:BD45. Item table FA:014D: no item has effect 3 (effects used 0,1,2,4,5,6,7). DEAD with normal items.
- AE80-AEA4 (AI FP spend) writes +1A of the acting monster only ($54). AI set-HP AEF0/AEF4 the same.
- Range of all AI operands (256 scripts): EA targets 13 14 15 16 1B 1C 1E 28-2C (all enemy side, AA4C/AA10/A9CB read table C2:A1F0), EB 13 15 16 1B, F2 0-4, F4 0-1, E6-E8 index 0-F. No out-of-table operand.
- Yoshi Cookie / Lamb's Lure on event monsters (byte 1E bits 2-3): only 145,146,159,173,174 among monsters with scenes or exits can vanish without their end script. Result stays 0 = won, same as the exit. No gain.
- Idea D: ally KO'd (state 40h) when the fight ends before state becomes C0h -> C2:9294 only fixes HP to 1 for C0h, so HP 0 would be written to the save block. Check.

## Second half (after the stat-add check)
- Correction: $7040 low bits are 0 = won or script exit (C2:50D8, C2:2743), 1 = LOST (C2:4D89, reached when C2:08B6 counts no ally standing), 2 = RAN (C2:5115). Earlier line above had 1 and 2 swapped.
- Item/spell effect numbers index two tables with no limit (items C2:BD45, spells C2:BD13). Items (FA:014D, byte 10h) use 0,1,2,4,5,6,7,FF; spells (FA:20F1, byte 0Ah) use 0,2,3,4,FF. All inside the tables. Effect 6 (max FP) sits only on items 73-75, whose first byte is 13h (no battle bit); the write-back never copies 7E:FA0D anyway. DEAD.
- Earlier Times (item 7E, 35CDD9-35CE08): sets $0B82, main loop C2:8E40/8E9C jumps back to C2:8D8B = loads party, FP, counters and formation again from 7F:F800 (C2:9124-9260). No write-back happened, EXP/coins zeroed (C2:91E8-91F0), monster variables zeroed (C2:A2C0-A2DF). Only used-up items stay gone. DEAD.
- Croco 2 (script 241, F9:5582-55A7): stores the bag at own HP <= 400, gives it back at own HP 0, only if bit 2 of variable 4 was set in the same fight, so a stale backup from an earlier fight can't come back. DEAD for item copies.
- Run chance table C2:2494 = 80, 50, 20, 0 percent by formation byte 2 AND 3 (C2:226F-2288). 3 = never. fightout_run.py lists script fights that allow running and what each event does after.
- Script fights that allow running: all test bit 1 (or call event 24 / 1008 / 1011 that do) except the tutorial 1396, the Forest Maze ambush 1556, and event 3681. Bosses that allow it: Factory 1904, 1911, 1921 (all test it), Jinx and Jagger 2066/2068 (tested).
- LEAD 1 (code only): event 3681 (Bean Valley beanstalk rooms 379, 380, pack 92). Sub-event 1011 sees "ran", but because 704A.2 was set at 20A3D5 it only clears it and returns (1EAF77 -> 1EAF9D), and 3681 goes on to remove the guard for good (20A3ED / 20A3FA). Running = beaten.
- LEAD 2 (code only): events 1332-1337 (Booster Tower ancestor game, room 195, pack 46, no running): nothing tests bit 0 after the fight, they jump to 1EE146 (puzzle reset). Losing there gives no Game Over; members come back with 1 HP (C2:9294-929C).
- No other event tests $7040 without a fight before it (scan of 4096 events), so the left-over "lost" bit has no reader.
- The 20 packs: all end by HP 0 or by a scene followed by EA remove. Pack 215 (Smithy pair) is the only one with a script exit (F9:5371-5373) and is not used by any event found. No flag, coin, item or stat command in any of their scripts.
- Idea E: a no-run boss fight ending as "ran" (would let events that call 1011 with 704A.2 set, like the last fight 3797, go on as if won). The "ran" ending (state 11h, C2:4CC5) is picked when $0700 bit 1 is set but $0708 bits 15 and 14 are both clear. B254/B28D clear only the $0708 bit before recounting, not $0700 bit 1, so an enemy standing up again after a wipe in the same action would do it. DEAD: monster-script show (C2:A770-A779) and ally un-KO after a good block (C2:CA60-CA69, CAB9-CAC2) clear both; call-in command D5 (C2:6964-69BA) does not clear, but no monster script calls it after its side was counted as wiped (scan of all blocks with EA remove, and of all six death blocks "fc 10 01 27").
- Idea F: run from Smithy's second form. Monsters 237/236 come in through call-in commands at 3AE884 / 3AE907 (battle event 82) inside pack 185. FA1E is written only at C2:9156, so it stays 0Fh of formation 308 = no running. The runnable formation 363 (pack 215) is used by no event or enemy found. DEAD.
