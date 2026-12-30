# General glitch hunt: first rounds, dead ends, open leads

## Dead ends
- DEAD: stale reads of $7043/$7044 across rooms. Every room change clears them (JP bot ROM, test run Dec 4).
  Drop all $7043.x/$7044.x rows in stale_read_candidates.csv. $7045, $7046, $7026/7, $70AC, $70AD, $70C0 survive.
- DEAD: Forest Maze L230 4-way selector ($7045/$7046). FORCED pokes warp, but every way into L230 resets the bits first.
  Casino reuse of those bytes is also cleared by its entrance event 2648.
- DEAD (legit): Bandit's Way L207 48 px platform. The trampoline (event 1537) does it.
- No exploit (static "wall" hits were model errors): L416 -> L341/L343; partial-quadrant tiles. L57, L112, L192 not gated.
- DEAD (skip): Kero room 301 pipe -> Land's End. Reachable with a FORCED Super Star ($7076.0 poke), but room 401 is a sealed pit; tunnel is one-way.
  Only other Super Star + bobbing save block gain found in a room scan: room 132, a ridge with no exits.
- DEAD: X menu during a jump for extra height. It freezes Mario and resumes the arc; opened while rising it turns into a fall.
  Chest k7 in room 301 is not a step either (top 222, ledge jump peak 221).
- DEAD (not a glitch): apparent "teleport" after a mid-air Boo battle in Kero was Game Over + Continue (save-load drop onto the save block).

## Held in one search (not ruled out; 600 s Go-Explore, d-pad + B)
- L324 Monstro Town, L182 Sunken Ship -> L183: 0 hits (~5,200 and 5,500 attempts).
- L153 Marrymore Chapel: 0 hits, weak (1,942 attempts froze in a scripted event).

## Open leads, ranked in bot\analysis (static only, nothing confirmed)
- IDEA: warp selectors set elsewhere: 1895 Factory trampoline ($7026), 2360 lugnut fall ($70C0/$7045),
  2410-2416/2433/2435 Forest Maze underground ($70AC), 3388 Johnny's room ($70AD), 621/622 Marrymore Inn ($704C.1).
- IDEA: entrance skips, e.g. Bowser's Keep L454 (doors closed only by entrance event 3376; warps 3351/3376 skip it).
- IDEA: untested rows: L35/L199 Booster Tower ledges, L125/L129 Pipe Vault, L381/L378 Bean Valley, L221 Factory, L202 gate.
- IDEA: L95, L5/L11, L507 need start states inside those levels.

## Known behaviour
- REAL (per a known route, not re-tested here): Ability Swap glitch gives Peach the Shocker. Intended in the route; don't "correct" it.
  ROM version and steps not written in these notes.
- Verified: with Super Star active, save block event 80 returns at once, so the block is a plain platform.
  Re-entering Kero from the world map resets the water to high.

## Open
- IDEA (untested): does a carried Super Star survive a Kero room change (StopBackgroundEvent in s3135)?
  Rooms that cut a carried star short by writing $7022: 206, 130/288, 133/135, 424/426/428, 437.

## Tested by script, result not recorded (scripts: scripts/lua/probes)
- Invisible Pipehouse Toad (obj 0x14, event 1397): can it be talked to after the "crash"?
  Setup uses test pokes.
- Mario's Pad intro: does hitting the save block yourself (sets $7052.7) skip or speed up the tutorial?
  Timing comparison, no RAM pokes.
- World map "previous location": WRAM $09F0 is copied to $70DE and some entry scripts pick the room by it.
  A possible wrong-warp angle; no result written.

## Hunt round 1 (Dec 24 2026). Code reading only, JP bot ROM. No emulator was run.
- DEAD: Forest Maze underground selector $70AC (ev 2410-2416). Only L242 uses it, and all 7 ways in (ev 2449-2455) set it to 1-7 first.
- DEAD (as a skip): Factory lugnut fall ev 2360 ($70C0/$7045). It can only go to L220, L222 or L239, and the entrance events of
  L220/L222/L239 (2359/2362/2409) store their own room number, so 239 is only there once L239 was visited.
- DEAD: Bowser's Keep L454 door skip. ev 3351 warps in without the entrance event, then jumps to 3376, which closes the doors anyway.
  The other warp (inside 3376) is the first-visit tour of the six doors, not a hidden menu.
- DEAD: ev 2416 bug at 1FB906: the $7045.3 exit clears $7045.2 instead. Harmless, L231's entrance event 2598 clears all of $7045.
- DEAD: $7045.0 left set after Bowyer (saves 011-017 have it). Every route from the world map passes L233, whose exits (2414/2415) reset it.
- IDEA (low payoff): $7045.2/.3/.4 left over from the Casino or Factory (save 047 has .4) are not reset on the way to L242.
  By the code, leaving L242 would then land in L229/L231/L227 instead of L225. Kill test: save 047 or a Casino visit, then walk there.
- IDEA (limited): $7026 at the Factory trampoline ev 1895. Every value lands in L475, only the spot changes. Already a known wrong warp.
- IDEA (limited): $70DE previous location. ev 3842/3843/3848/3849/3854 use it to pick between two entry spots per visit;
  Land's End ev 1565 goes to L407 on 39 or 45. No route to a foreign value looked for yet.
- NOTE: the BizHawk bot does not start as is. Its scripts use bot, but it now sits in SMRPG-LazyLocke\bot,
  and launch.bat looks for BizHawk one folder too low. Fix the paths before any emulator run.

## Hunt round 1, emulator and code tests (Dec 24 2026). JP 1.0, BizHawk bsnes. Nothing REAL. Full list: round1-2026-12-24/IDEAS_ROUND1.md
- FORCED: Forest Maze stump event 2416 obeys leftover $7045 bits. Save 010, stump in L235: 00 -> L227 (normal), 01 -> L226, 02 -> L228, 04 -> L229, 08 -> L231.
  One run each. .0/.1 are reset before L242 in real play (see above), so only .2-.4 could matter, late in the game. Script: forest_stump_flag_test.lua.
- DEAD: item copies by opening the menu during a script. Menu opens 10 frames after X, then 0 bytes of $2000-$31FF change in 200 frames (saves 002, 013, 045).
- DEAD: item, gear or coin copies through Game Over. FORCED lost fight from save 025: all four went back to the save; EXP and an edited defense stat stayed.
- DEAD (code): buying from scripts with too few coins. All 7 charges without their own balance read call event 274 first, and it refuses.
- DEAD (code): background script overwriting the main script's $7000. Each thread has its own copy (C0:3E60). Main and entrance threads share one.
- DEAD (code): timer or background script carrying a warp, fight or item into the next room. The ones that outlive a room hold none of those.
- Entrance skips: 26 of the 79 warps that skip a meaningful entrance event can return control without running it (entskip.py). Not tested one by one.
- Bot path fix: bot\hunt has a working node with its own SaveRAM folder. launch.sh N starts it, cmd.sh hN file.lua runs a script. 

## Second list of 15, with tests (Dec 24 2026). Headless Snes9x. Nothing REAL. List, inputs and scripts: item5-2026-12-24/IDEAS_ITEM5.md
- REAL but KNOWN (JP 1.0 4/4, US 3/3, rechecked by a separate check and held; HUMAN per the 2021 route, these exact inputs not tried by hand): party swap in the menu during a Super Star = the Ability Swap. Real EXP, no edits: Peach 11->12 in Mallow's slot got atk +4, matk +5 (control +3, +4).
  Save 029: box (B 1 frame, X 0-2 frames later), down x6, A, swap Peach and Mallow, touch 6 enemies. Move gain or loss not shown without edits (an edited run had Mallow miss his level 10 move). Inputs: smrpg-star-swap\INPUTS.md (main list works at start delays 0, 3, 11, 18; delays 7, 20, 37 need their own lists, also there)
- FORCED (JP + US): a Super Star never ends if a healing effect reuses its timer (slot 3, $7E:0256; events 397, 3820, 3288 overwrite 3076/3079). Still on after 4,000 frames.
  No known route: a star lasts 600 frames, the shortest walk from any star box to a healer is 608 plus doors. Reopen if Mario can move faster than 2 px a frame.
- Not found: star running out in a script to give free movement. JP, FORCED star: L207 entry scene, talks in L485, L337, L49, L251.
- Not found: X while crossing an exit. 28 press frames at L76 -> L207, save 002, JP + US: always a normal menu, then the right room.
- DEAD: menus changing the star prize index $7E:004C (save 029, 7 menu rows, JP + US). It stayed 5.
- DEAD: leaving a room during the grace time after fleeing. FORCED $707C.3 survives the exit, but enemies in L76 and L263 still start fights (JP).
- DEAD (code): gift with a full bag while X is pending (C0:C592); fleeing versus room timers on slot 1 (no room has both).
- DEAD (code, JP 1.0 + US): key item overflow through C2:BC79 (checks 30 slots, list has 15). Only battle script command $BD (C2:625A JP, C2:6266 US) reaches it. Corrected: "no use found in banks 35/3A/02" was wrong, there is one use, see the next entry.
  Max key items by scripts: 14 (one of each; duplicates not ruled out). Field add C0:C301 stops at 15; items and equipment check 30 of 30. No emulator run, no save state.
- DEAD (code, JP 1.0 + US): key item overflow through battle command $BD. One use found: 3A:A757 (BD 80 00, Rare Frog Coin), battle event 0, run by Croco 1 (monster 240) at 0 HP. Corrects "no use found in banks 35/3A/02".
  Needs 15 key items before Croco 1 (early key items not traced). Walked from the pointer tables; every other BD byte in 35:0000-FFFF, 3A:6000-FFFF and C2:E654-FFFF is data. No emulator, no save state. Script: smrpg-hunt-bd/scripts/walkbd.py
- DEAD (code, JP + US): the same overflow with a full list from a mid-save reset or the swap's bag rewrite. The routine takes the first byte equal to FF from F8A0 to F8BD and writes 80 there, so it can only lower a byte, never raise one. With no FF nothing is written and the coin is lost.
  In order after the list: F8AF coins (FF at 255, 511 or 767 coins: lose 127), F8B0 coins high byte, F8B1 FP (overwritten from 7E:FA0C after the fight), F8B2 max FP, F8B3-F8B4 frog coins (same loss at 255, 511 or 767), F8B5-F8BC file name, F8BD counter (restored from 7E:E010 after the fight).
  The file itself looked possible on paper: key items are bytes A0-AE and story flags start at 3F0, so a reset cut at CF-3C0 keeps late key items over an early story. The byte reached is what kills it. No save seen with a full list (55 JP saves, the most is 2). No emulator run.
- Corrections from the memory map (code reading, not rechecked here): items have 30 slots; key items start at $7F:F8A0 with 15 slots; $3042 is a short wait counter,
  not a battle flag. Floor trigger height is unsettled (16 or 8 px per unit).
- NOTE: the star's timer keeps counting while a room-entry script runs (L207, JP), unlike what an older note says about timers.

## Exit and event on the same tile (Dec 24 2026). Closes idea 8 of the second list. Nothing REAL. Files: exit-event-2026-12-24
- DEAD (code + FORCED tests): skipping an event or getting a wrong room from a tile that is both. One check sees both on the same frame (C9:8165-81A2): the event starts first,
  the exit waits in $3174 and leaves by the same exit once scripts end (C0:0504). A warp inside the event clears the waiting exit (C0:03E3). Exact list: 24 exits in 20 rooms, JP and US.
- Tested, Moleville L279 -> L281 scene (event 3205; save 021, FORCED room and flag $7057.3): 1,890 jump/walk timings each on JP and US. Event ran 1,854 times, 36 never reached the tile, exit alone 0.
- Harmless: where the event sits higher than the exit, height picks which one fires. Kero L58 -> L57/L56 and L284 -> L289 end in the same room either way,
  16-32 px apart (JP, save 005 and 021, FORCED room and position, one run per spot).
- Harmless: two rooms have one exit tile the event does not cover. L193 -> L197 there leaves without event 2339 (JP, FORCED position), which only changes objects in L193.
  L64 -> L156: the exit and event 601 go to the same spot (code only).
- Trigger height, from code (C9:6CED, C9:6FEE): a trigger's z is 16 px per unit plus a half-unit bit; its extra height is 8 px per unit. This settles the "16 or 8" note above.

## Timer scripts and floor triggers (Dec 24 2026). Headless Snes9x plus code, JP 1.0 + US. Nothing REAL. Scripts: timer-scripts-2026-12-24
- DEAD (as a skip): crossing a story trigger while a timer script runs. Same 30 timer scripts on JP and US; the ones that leave Mario free last 0 to 2 frames, or sit in rooms with nothing to skip (143, 152). Star end (save 029, buttons only): 2 px before the level-up screen, 4 px after.
  Triggers and exits are only delayed: standing on an exit, it fires 1 frame after the script ends (L207 and L263, FORCED). Only the star timers survive a room change.
- FORCED (JP + US): the star level-up script (event 254) waits for a free object slot. With the list full it ran on for more than 10 but under 80 frames, and Mario could walk (9 rooms, one run each; flag and timer poked).
  No use found: in the rooms up to 4 doors from the 6 star boxes, none has star level-ups, something to fill the list and a story trigger in reach. In Moleville L288 the trigger that ends the star (event 3230) comes before the enemies.
  Reopen if a room is found where extra objects can pile up during a star level-up. Objects made by movement scripts were not fully searched.

## World map "previous location" $70DE (Dec 24 2026). Headless Snes9x plus code, JP 1.0 + US. No useful skip. Files: prev-location-2026-12-24. Closes the $70DE idea above.
- How it works: only a move on the map writes 7E:09F0 (C3:7F05 US, C3:7E8E JP); pressing A on a location copies it to $70DE. Re-entering without moving uses the old value. $70DE has no other writer found.
- Readers (same on JP + US): ev 3842 Mushroom Way (10 -> L205, else L203), 3843 Mushroom Kingdom (9), 3849 Rose Way (18 -> L66, else L79), 3848 Pipe Vault (18), 3854 Booster Pass (26 -> L101, else L100), 1565 Land's End (39/45 -> L407, else stay in L137).
  All have a default. Any unexpected value gives the area's start, except Mushroom Kingdom and Pipe Vault, where it only picks another spot in the same room.
- DEAD: save and reset. Boot clears 09F0 to 0, which gives the default (JP + US; all 54 JP boot states also read 0). State 28, buttons only, out to the map and A without moving: $70DE = 0, back in L137 (one run each).
- DEAD: other code changing 09F0. Poked marker A5, random buttons from 54 JP states, 3 seeds (menus, 22 fights, room changes): it only changed after reaching the map. Shops, minigames and full story scenes not covered.
- FORCED (JP + US): 09F0 survives Game Over + Continue, although the save is restored (saves 002 and 033 JP, 002 US; HP poked to lose). So an old save can meet a later "previous location".
  FORCED (JP + US): save 028 (saved in L137), 09F0 poked to 39, out to the map, A without moving -> L407, the far end of Land's End, whose exit opens the path to Bean Valley. One run each.
  By buttons it needs: save in L137, clear Land's End, step off Bean Valley on the map, lose a fight, Continue. That plays the area once before skipping it, so it saves nothing. HUMAN, not run end to end.
  Rose Way, Mushroom Way and Booster Pass: no save block (event 80) found whose room leads out to them without a map move. Reopen if Bean Valley (39/45) can be reached without Land's End, or if a Game Over can load a different file.

## What survives Game Over + Continue (Dec 24 2026). Headless Snes9x plus code, JP 1.0 + US. Nothing REAL, no useful leftover found. Files: gameover-2026-12-24
- How it works (code, C3:7B4C US / C3:7AD5 JP): the save's 2 KB goes back to 7F:F800, then level, HP, base stats, EXP and moves of everyone in the SAVED party are copied over it from the lost game, and HP is refilled.
  So keeping EXP is deliberate, not a glitch. Gear, items, coins, flowers and $7000-$70FF come from the save. Kept stats don't include gear bonuses (Lv 1 Mario with gear: attack 20, defense 0), so swapping gear can't pump them.
- DEAD (code, US read, JP has the same writers): Continue loading another file. 40:07FE is written only by New Game (FF), by loading a file and by saving; moving the cursor or cancelling does not touch it. This answers the "different file" reopen note above.
- FORCED (JP + US): New Game, no save made, then lose -> the title screen without a reset (40:07FE poked to FF). 09F0 stays, but New Game from there had the same $7000-$70FF, items and stats as a clean boot. Loading another file from that title was not run.
  DEAD: title cursor 7E:092A left out of range (would load a file that isn't there). The title sets it to 0 first (JP + US).
- FORCED: about 55,000 leftover bytes filled with junk right before the load, same inputs with and without. All 54 JP saves, 70 random moves each: 43 identical, 11 differed. No wrong room, item, stat or story flag traced to a leftover.
  10 of the 11 were unchanged once 7E:1D00-1DFF was left alone; of the ones traced, 28 and 29 were a 1-pixel shift and 11 a small change in $700C and $70A6. What was left in save 29 was 40:254F, battle scratch. US, 6 saves: only save 5 differed (40:22C3, fight timing).
  Fight won in save 2 (JP, stats edited): same EXP and coins with 3 junk fills. World map from save 28 (JP + US): identical with junk everywhere except 09F0. Not confirmed: flags after a won fight in save 29.
- DEAD (for this route): Super Star timers (7E:0250-0257 are cleared by the load, C0:0A9A US) and the item backup 7E:E7E0 (only one battle script command uses it, C2:AEBA US; items come from the save anyway).
  A script that restores that backup without storing it first in the same fight was not searched for (idea 4 in IDEAS_ROUND1.md).
- Limits: short random play, few room changes, no shops, minigames or long story scenes. All losses used edited HP and defense. Bytes that were 0 in every save were junked in JP save 2 only.
  Reopen if something in 7E or 40 is found that is read long after a load, like 09F0.
- NOTE for scripts: two emulators in one Python process share memory unless each loads its own copy of the DLL file.

## Round 2: 15 more ideas (Dec 25 2026). JP 1.0 only, not checked on US. Code and script reading plus one emulator test. Nothing REAL. List and scripts: round2-2026-12-25
- DEAD (code, JP): empty one-time Frog Coin shop (shop 3, L212/L308). Its cursor would reach 255 with no items, but event 1148 refuses when all 5 are sold and buying the last one closes the shop.
  C3:3A1E, C3:3AD2, flags $704A.4 to $704B.0. Reopen if anything else can open shop 3. No save state.
- HELD (JP, save 006, FORCED position): Midas River payout event 1873 pays $702A with a "paid" flag that each room change clears, but its NPC did not respond in L67.
  189 spots around object 13, A pressed facing 4 ways: only event 3479 (the Toad) started. Reopen if that object can ever be talked to. Script: midas3.py
- DEAD (code, JP): Yo'ster race numbers mixing with cookie talks 460, 932 and 933; they check $7044.5 first. Talks 931 and 3600 not traced.
  A scan of every room for background scripts writing a number that a talk uses later for a reward, fight or warp found only L34 (race.py).
- DEAD (code, JP): bonus screen cursor (C2:E22D), selling before the price updates ($094E guard, C3:3E3C, C3:3F26), levels past 30 (EXP table), selling key items.
  Shop sold-out flags do not overlap the script flags found in $704A-$704B. Equip command value 7 is never used.
- DEAD (JP 1.0 + US, code; box bit tested FORCED on both), was an IDEA: 28 reward scripts have no "given" flag of their own (noguard.py). The 8 not traced before (events 1546, 1808, 1823, 2502, 2585, 3238, 3247, 3310) cannot be collected twice. Normal play only: a mid-save reset can put the old file's "taken" marks back (see the reset entries).
  Boxes and objects have saved "taken" bits at BW-RAM $3D80 and $2D20; only Belome's paid fortune refills a box. Exception: 2502 has no bit, the story stops it (its room is only reached in the intro). State 028, L137 box, reward-twice-2026-12-25/scripts/t3.py.
  Limits: only that one Land's End box was tested, one run per ROM, with Mario's position edited. The other 7 scripts, a Game Over, and save + reload rest on code reading. One movement script (inside event 3729) did not parse to its end.
- DEAD (JP 1.0, code): events 1169, 3479 and 2630 (ideas 10 to 12) cannot pay twice or play for free.
  1169 zeroes its counter first, 3479 needs $7043.1 from a finished run (its ticket flag is $7079.1, not $7059.1), 2630 checks Frog Coins before every game.
- Ideas 13 and 15 of the list are untested (two item boxes on one timer, Signal Ring check). Both low payoff.
