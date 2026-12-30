# snapshot: party and story flags copied at different moments (JP 1.0, code reading only)

## Ideas written down BEFORE reading (cheap first), with what would kill each
1. Save menu: image 7F:F800 packed when the block is touched, flags/party written later or earlier. Killed if party + flags are packed in one routine, same frame.
2. Save menu cancel, then save again (or a second slot): image left half old. Killed if it repacks on every opening.
3. File select previews load other slots into 7F:F800 (each cursor move?). Cancel back to New Game or load a different file: image = mix. Killed if load copies the full 800h.
4. Erase / copy on file select: leaves image of another file. Killed if no such thing, or a full copy follows.
5. Game Over: keeps lost-fight party stats, reloads the rest. Which of the two parties does it use? Party count from the save, flags from ...? Killed if both come from the same 800h copy.
6. Pack FFFF (hidden battle party): battle swaps the party for a fake one, restores at C2:9250. If you die, run, or win through a different exit, restore skipped or run twice. Killed if every exit restores.
7. Script scenes that pack the party without a save (C0:0035 callers): open X menu, change party (Swap), close: party written back from the image. If a script changes the party while the menu opens, old image goes back. Killed if menu's party write-back is from a pack in the same frame.
8. Minigame/World map/Beetle Mania modules use 7F:F800 as scratch: then saves or X menu use a dirty image. Killed if no write to 7F:F8xx-FFxx except pack.
9. Silly: Level-up/star/battle writes 7F:F800+big index landing on image offsets 3C0-3CF (party) or 452 (Swap byte in the image), then the game unpacks from it without saving.
10. Silly: Save while "never saved" flag, New Game after a Game Over: image keeps old party bytes and the new game pack only fills part.
11. Silly: Quit from the X menu right when a room change is waiting: position from image older than party.
12. Silly: SA-1 and S-CPU copy at the same time (party pack during SA-1 join command): torn copy.

## Notes while reading
- Pack C0:0B43 copies party ($3032-3037), $3176, camera, positions AND flags 40:3000-30FF, 2D20-2ECB, 3D80-3DBF in one go. Only entry: service 6 (C0:0035), only caller that sets $40=6: C3:5064.
- C3:5059 turns NMI off (STA $4200 = 01) before setting $40=6, so the "NMI resets $40 between STA $40 and JSL" race cannot happen. After pack: 4F9A slot, 4D22 last slot, 4BD4 checksum + MVN to BW-RAM at 4C16, NMI on again at 5074. So every write to a slot is packed fresh. Ideas 1, 2 dead.
- Load: C3:4CFD copies full 800h slot -> 7F:F800 (4D1A). Previews (4A33.., 4ACE, 4AE6, 4B65) read 40:0000 direct, never the image. File select input is blocked (0964 != 0) after a pick. Idea 3 dead. No erase/copy exists in the handler 4DDD-4F75 (4 slots, new game, mono/stereo). Idea 4 dead.
- C3:489A -> C2:0000 -> C2:98ED fills 7F:F800-FFFF with FF then 0xB5 bytes of start stats. So a New Game image has FF in party + flag area until the first save. Only unpacked when $5F != 0.
- Unpack party C0:0C4E called only at C0:034B, flags C0:0D31 only at C0:035C. Between: 0A9A, SA-1 cmd 8, 1AE0, 9958.
- Game Over C3:7AD5: old image -> 7E:F800, slot -> 7F:F800 full 800h, then per member of the SAVED party 12+4 bytes stats back. Party and flags both from the slot. Idea 5 dead.
- Hidden fight party: $0B64 set only at C2:90BA when $48 = FFFF. $3032-3035 swapped at 9236-923F, put back 924D-9256 around JSR 95F4, before the fight loop (9259). Items F864-F8B5 parked 7E:F000 (9996), restored C2:99B9 called from 8EA4.
- Game Over stack: C0:571D LDX #1FFF / TXS before JMP 02CD, so repeated Game Overs do not leak stack. Dead.
- Fight pack FFFF: no script has 4A FFFF; op 49 events (pack from $700E) all use constants or the enemy table (events 16-20). 0B64 = 0 in all other fights. Dead for real play.
- X menu does not use the image party at all: Swap writes $3033+ live (C3:63B5-63C0). Menu write-back C3:7251 -> 72CF only writes 20 byte stat records.
- C2:DDBA (party size 5 written to $3032): no caller or table entry found, looks like left over test code.
- Load order: SA-1 cmd 8 sets default object bits (C0:9870, C9:4D0C), 9958 waits for SA-1 (JSL 7FF760), then 0D31 puts the saved bits over them. No race.
- Modules 0D (end scene, events 3797-3803, rooms 441/496/505) and 0E (title) unpack to 40:3D00 over the taken bits. Only at the end of the game / title.
- NEW question: 40:3100-31FF ($7100-$71FF) is NOT in the pack and NOT cleared by BC26 (100h bytes from $7000). So these script variables keep their live value through save+load, Game Over, New Game. Who reads them?
- $7100-$71FF: no script reads any of it (decoder: only 3824 writes $7100). Dead.
- Command FD AC reads 7F:F800+n (the image!) into $7000: only event 2063, n = C0 (F8C0). No script reads the packed party/flags. Dead.
- Save block rooms (42) and rooms where someone joins or leaves (18, 23, 29, 154, 191, 202, 232, 243): no overlap. Threads that run beside the save block (rooms 137, 141, 153, 237, 251...) only do ride / timer things. Dead for Swap.
- Buffers: C9:6CA3 copy ends at 7F:F391; no store found into F8xx+ other than the item/stat code and the pack. Ideas 8, 9 dead (static scan, indexed stores not bounded one by one).
- S-CPU waits for SA-1 (7FF7B2 = C0:0A44) before scripts run (C0:05F1 -> 0601), and join/leave (C0:4200/421F) wait too. Idea 12 dead.
- Left: C2:A01E runs WITHOUT parking the flags (C0:07D8 from FD 4B, C0:07E2 from FD 64). Which BW-RAM does it use?
- C2:A01E = C2:DC3C, the map star EXP routine, no BW-RAM objects. BUT it keeps its own snapshot of the party in WRAM: $0820-0828 (record offsets), $0830 (count), $0810+2i (level at start), $0811+2i (levels gained). Taken once at star pick-up (C0:07E2 clears $0810, then DC71-DCC9), reused on every kill (DC69 LDA $0810 / BNE -> DCCB) and by the level-up screen C2:99CE after the star. $3033 is read live next to it (DCDD, DEB7).
  -> IDEA A: Star running + X menu + Swap: snapshot order and live order differ. Wrong person gets bonus / moves? Read on.
- Level-up screen: character id from LIVE $3033+slot (C2:DEB7 -> $3498), record to write from SNAPSHOT $0820+2*slot (C2:DF53, E08B, E2AE, E49A). Growth table and learned move use $3498, the write goes to the snapshot record.
- Star boxes (event 3072) run 35 EF = X button off until 3079 runs 35 FF. But the Land's End star, event 1735 (room 148), has NO 35 EF. So X menu should open while that star runs. Check 1736/1551 and how it ends.
- IDEA A (star + Swap) is REAL but KNOWN: log lines 74-75, "Ability Swap". Not new. Event 1735 = title demo room.
- New idea B: a room change clears temp bits $7043/$7044/$70AE/$70AF (C0:0B0D) but a LOAD does not (C0:81E3 path goes to 0AC7), it brings them back from the file. So after a load the room's scripts can see temp bits that are normally 0 when a room starts. Check the 42 save rooms.
- Idea B read: 42 save rooms, entrance scripts that read temp bits after a load: 3135 (rooms 62/301: dialogue + pause only), 2477 (251: NPC moves), 1782 (317: tests 7044.7 "loaded" first, then event 15), 2620 (472: spawns object 31), 611 (room 7: beanstalk/NPC talk). All local scenes, no party command, no $7062 write. CLOSED for Swap.
- Bank C3 block moves into bank 40 (13 left open in swap-no-corruption notes): all read, none touches 40:3000-30FF or 3D80 except the save itself (4C16) and title/end modules (B937, CE64).
- Service 7 (C9:E025) only reads the pads to detect controllers ($41). C1:D793/D7AB read as nonsense code = data. Fight NMI C2:0656 jumps through $3070; the handlers behind it were not followed.
- Script writes to $7062 rechecked: bit 2 only at event 1331 step 48; bits 4-7 cleared by 273; no other way.
RESULT: no lead for Swap survives here. Party and flags always travel together (pack C0:0B43 from C3:5064, unpack C0:034B + C0:035C, Game Over C3:7B08 from one slot). Code reading only, no emulator.
Not covered: C9:59B3-6FC9 indexed stores with data bank 7F, C3:0571 sprite list length, the handlers behind $306E/$3070/$3072, events 3809/611/602/2600/2476/397/2621 in full.
