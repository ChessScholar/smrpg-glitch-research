# engine: the script engine itself (JP 1.0, code reading only)

## Ideas written before starting (cheapest check first)
1. Lost mailbox message: op 50 only posts command 16h to the second CPU (SA-1). If that CPU is still busy, C0:8169 (STZ $00) wipes the message and Bowser never joins.
2. Self replacement: a script that starts another script in its own slot (40, FD 46, timers) and then pauses writes its old pointer (C0:5767) over the new record, new bank + old pointer.
3. Nested script call: only one return slot ($02/$04 vs $03/$06). A call inside a call in another bank returns to the wrong bank.
4. Loop memory ($08 count, $0A pointer) left over when a loop is left early or a called script has its own loop: D7 jumps to an old pointer in the current bank.
5. Background scripts (slots 4-6) without the "kill on room change" bit run on in the next room.
6. Timers (44/45) firing in another room or in the middle of event 1331.
7. Both CPUs change $316C (TSB/TRB) at the same moment: a script marked dead or alive by mistake.
8. Exit and event trigger touched on the same frame: event 1331 starts, room changes under it.
9. $3176 is saved in the file (slot 3C8h): a save made while it is 2 loads a game where touches work during scripts.
10. Game Over (FB) kills only its own slot; other slots live through the reload.
11. Silly: L+R+Start+Select between ops 48 and 50. Silly: interrupt handler changing X or the data bank between ops.
12. Silly: walking off a script: jump targets outside the script, running past its last byte, commands whose handler eats a different number of bytes than expected.
13. Variable room numbers: script warps, world map stops, saved room word, exits with a bad number.

## Engine map (read)
- S-CPU runs the scripts: C0:3C47 (called once per frame from C0:0601). Slot order each frame: one of slot 1, 3, 2 (bits 02, 08, 04 of $316C), slot 0 only if it is the only one of the four; then 4, 5, 6.
- Record 40:2F58+18h*t: 00 flags (80 paused by text, 40 in a call, 20 kill on room change), 02/04 bank+pointer, 03/06 bank+pointer inside a call, 08 loop count, 0A loop pointer, 0C objects held, 0D/0E own copy of $70A8/$70A7, 10 wait type, 11-15 wait data.
- Loop C0:3E93: no counter, no frame check, no interrupt check. It is left only through C0:575F (wait), C0:5752/575A (end), FB, FC.
- SA-1 side: loop C0:8169, message in $3000 (seen as $00), idle flag $3001. Command 10h = touch check C0:826F, 16h = join, 17h = leave.

## Results so far
- Lost message (idea 1): CLOSED for join. Scripts run only after C0:05F1 (JSL 7F:F7B2 = wait for SA-1 idle). Every poster a script can reach waits right after: 4202, 4221, 4411, BA53. Posters without a wait (2C57, 2E34, 2F6E) are called only from room load. C0:3682 also waits first, so touch check 10h (C0:05E8) can't be lost in lag either.
  One spot without an explicit wait: after a fight or menu inside a script (C0:0393 posts 0Ch at C0:0436, then only 3 screen waits at 0439, 047B, 0488 before C0:04B3 returns to the script). A join or "create NPC" straight after a fight would be the only risk. No join has that (331 op 69, 668 op 130, 729 op 74, 1331 op 50, 2448 op 88: all follow a text or a pause; Geno joins BEFORE the Bowyer fight).
- $316C race (idea 7): CLOSED. S-CPU changes it only in C0:BBB5 (before the message), 3C47 (after the wait) and room load; SA-1 only inside messages 10h/11h.
- Background scripts over a room change (idea 5): CLOSED. All 180 uses of command 40 have the 2000h kill bit; killed at C0:3325-335B and C0:BAEF.
- Self replacement (idea 2): FD 46 in a slot 0 script would break the pointer. 37 uses, homes are entrance scripts or background scripts. 3507/3508 to check.
- Loops (idea 4): only one loop crosses banks: event 3738 (E0:B6F3) around event 275 (DE:1277). 275 returns either with count 0 or with $7000=0, and 3738 then jumps past D7 (E0:B6FA). CLOSED.
- Call inside a call: only same-bank ones (531>265, 403>293/395, 3389..>3479). Return works, only the outer rest is skipped, same for every player.
- Event 580 (entrance of room 93, Rose Town during Bowyer, treasure house 1F): op 2 is D2 05 01 = "jump to DE:0105", the pointer table! A typo for D0 05 01. Only runs if object 22 is present in room 93.
- Op 32 jumps when the object is ABSENT (C0:4187 LDA $07,x / 4189 BPL jump), the tool text says the opposite. Event 3363 (ball solitaire) agrees with the code.
- 3363: cells 0-15, object numbers 14h-2Ch at most (gates cell&2, cell&8). 3355: 0Ch-1Dh. 3372: FD 42 first, never set back. None reaches 38h.

## Second half
- Swap flag to Bowser: ops 48, 49, 50 of 1331 run in one go. Set-bit code C0:525A > BC8E > BRL 3E93, no wait. First op after them that waits: 53 (DE:DF8C, pause). CLOSED.
- Middle of 1331: nothing jumps into DE:DE66-DF9A from outside, no other script starts 1331, no other number shares its address, the byte before it is FE (DE:DE65). Only trigger: room 202 floor field. CLOSED.
- Self replacement: engine_slots.py follows 1823 started scripts. Only 78/79 (room 510, no door or warp leads there) and 1371/1372/1385 (FD46 followed by return, safe) start something in their own slot. 3507/3508 not on the list. CLOSED.
- Script number from memory: FD D0 is used once, event 78 (DE:0DAC), room 510 only. All other starts take the number from the ROM or from the object (+52/+53, writers C0:8AC8, 8C56-8C71, 8DC2, 8E0B, 9359, C9:4602, 470A, 490D, 4A18; the C9 ones and C0:9359 not followed to the end).
- Room 0: script numbers 3871-4095 all go to E0:DFC9 = warp to room 0 (US: same). Biggest number used by any room is 3836, by the world map 3870 (E0:DFC2). One too high would be the debug room. World map stops 0-53 use 3840-3870, their links never lead to stops 54/55, and 54/55 would use 3840 too. Event 3087 (warp to 0) has only room 0 as home. CLOSED.
- Rooms with no way in (static list): 1, 8, 30, 50, 140, 146, 170, 240, 241, 248, 256, 292-300, 382, 431, 436, 444, 494, 510, 511.
- Loops: a loop end with a finished count just falls through (C0:54A6). Op D6 stores memory-1 (C0:5499), so a 0 would mean 65,536 turns. Picker at DE:A952 has a lowest value of 1 on the bet/give paths, others have a zero check. Marrymore Inn 611 (DE:73EC) counts $700C, zero case not followed (it only takes coins and stops under 100).
- $3176 in a save: rooms with a save block and FD41/42: 0, 137, 141. 137/141 are Land's End, after Bowser. A room change clears it (C0:0B19). CLOSED for the goal.
- Timers 3075, 3076, 3079 read: tint, star music, star end. None sets the Swap flag or changes the party.
- 3805 target (E0:CFEA) = tail of the credits script 3797. No use.
- Room 93 typo: F2 commands for room 93 in all scripts name objects 24 and 25 only (event 529). Object 22 not named. Action scripts (bank E1) not checked.
