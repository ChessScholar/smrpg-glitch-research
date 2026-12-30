# Other glitch ideas: scripts

What came out: [docs/general/closed-ideas.md](../../docs/general/closed-ideas.md) and the full log [findings/general-hunt.md](../../findings/general-hunt.md). How to run these: [../README.md](../README.md).

| Folder | What it was for |
|---|---|
| [round1-2026-12-24](round1-2026-12-24/) | 15 places where the game trusts something it does not check |
| [item5-2026-12-24](item5-2026-12-24/) | 15 more |
| [round2-2026-12-25](round2-2026-12-25/) | A third list of 15 |
| [timer-scripts-2026-12-24](timer-scripts-2026-12-24/) | Timer scripts against floor triggers |
| [exit-event-2026-12-24](exit-event-2026-12-24/) | Exit and event on the same tile |
| [gameover-2026-12-24](gameover-2026-12-24/) | What survives Game Over and Continue |
| [menu-7th-move-2026-12-24](menu-7th-move-2026-12-24/) | 7th special cast from the pause menu |
| [fp-battle-2026-12-24](fp-battle-2026-12-24/) | FP cost of page 2 specials in battle |
| [smrpg-hunt-bd](smrpg-hunt-bd/) | Battle command BD in every battle script |
| [smrpg-star-swap](smrpg-star-swap/) | Party swap in the menu during a Super Star |

## round1-2026-12-24
Notes: [IDEAS_ROUND1.md](round1-2026-12-24/IDEAS_ROUND1.md)

| File | What it does, in its own words |
|---|---|
| [entskip.py](round1-2026-12-24/entskip.py) | entskip.py: warps that skip the entrance event AND hand control back in that room without running it |
| [game_over_test.lua](round1-2026-12-24/game_over_test.lua) | B: FORCED fight, party HP 1, die, Continue. What is kept? |
| [hlib.lua](round1-2026-12-24/hlib.lua) | hlib.lua: helpers for the hunt lab. States load from bot\\states (read only); new ones save to hunt\\states. |
| [into.py](round1-2026-12-24/into.py) | into.py level...: every way into a level (exits, event warps) with the source rooms |
| [launch.sh](round1-2026-12-24/launch.sh) | launch.sh N: start hunt node hN (JP ROM, own SaveRAM folder) |
| [menu_freeze_test.lua](round1-2026-12-24/menu_freeze_test.lua) | A: does the field (objects, scripts, timers) keep running while the pause menu is open? |
| [node.lua](round1-2026-12-24/node.lua) | node.lua : one BizHawk instance of the SMRPG bot ("main" or worker "wN"). |
| [race.py](round1-2026-12-24/race.py) | race.py: main-thread events that read the shared accumulator $7000 after a pause, in rooms where a |
| [who.py](round1-2026-12-24/who.py) | who.py addr[.bit] ... : every event/action that reads or writes an event-memory address (JP ROM) |

No description inside, mostly helpers (see the notes): `dumpev.py`, `forest_stump_flag_test.lua`.

## item5-2026-12-24
Notes: [IDEAS_ITEM5.md](item5-2026-12-24/IDEAS_ITEM5.md)

No description inside (see the notes): `scan.py`.

## round2-2026-12-25
Notes: [IDEAS_ROUND2.md](round2-2026-12-25/IDEAS_ROUND2.md)

No description inside (see the notes): `h.py`, `midas3.py`, `noguard.py`, `race.py`.

## timer-scripts-2026-12-24
| File | What it does, in its own words |
|---|---|
| [cap5.py](timer-scripts-2026-12-24/cap5.py) | FORCED, vanilla ROM: star flag on, event 254 re-armed again and again until it gets stuck waiting for a free object |
| [late.py](timer-scripts-2026-12-24/late.py) | FORCED: does an exit under Mario fire when the timer script ends? L207 exits (JP/US), stall made as in cap5 |

No description inside, mostly helpers: `cap4x.py`.

## exit-event-2026-12-24
| File | What it does, in its own words |
|---|---|
| [pair.py](exit-event-2026-12-24/pair.py) | FORCED placement: put Mario on a shared cell on the ground / in the air and compare where he ends up. args: tag, save, list index |
| [tiles.py](exit-event-2026-12-24/tiles.py) | Exact cells (C9:6F6F, C9:6DA9) shared by an exit and an event trigger, per room. |

No description inside, mostly helpers: `h.py`, `t279.py`.

## gameover-2026-12-24
| File | What it does, in its own words |
|---|---|
| [e7.py](gameover-2026-12-24/e7.py) | FORCED: stale backup 7E:E7E0 = 0x60.. before the load, then fight, open the item menu and cancel/use: does it ever reach the live items? |
| [ff.py](gameover-2026-12-24/ff.py) | FORCED: 40:07FE=FF (as after New Game with no save made), lose, land on the title. What is 7E:092A? |
| [fight.py](gameover-2026-12-24/fight.py) | FORCED: junk in leftovers, then same walk into a fight and same A mashing until it ends; compare flags, items, coins, EXP |
| [junk.py](gameover-2026-12-24/junk.py) | FORCED: overwrite memory that Game Over's load leaves alone with junk, replay identical inputs, look for any change in play. |
| [mapt.py](gameover-2026-12-24/mapt.py) | FORCED junk before the load, save 28, walk out to the world map, press A; 09F0 left at 0 (already covered elsewhere) |
| [ng.py](gameover-2026-12-24/ng.py) | New Game after a no-save Game Over (FORCED FF + lost fight) versus New Game from reset: compare what the game keeps. |
| [win.py](gameover-2026-12-24/win.py) | FORCED: junk leftovers, strong stats, same inputs, WIN a fight; compare everything kept afterwards |
| [xr.py](gameover-2026-12-24/xr.py) | find references: long/abs operands to addresses |

No description inside, mostly helpers: `lose.py`, `tr.py`.

## menu-7th-move-2026-12-24
Notes: [NOTES.md](menu-7th-move-2026-12-24/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [b10.py](menu-7th-move-2026-12-24/b10.py) | does a status from the menu cast (Poison Gas, Terrorize, Mute, Sleepy Time on Geno) survive into the next fight? |
| [b5.py](menu-7th-move-2026-12-24/b5.py) | step 2, corrected: the menu builds the list from its own copy (move bytes at +20), so the moves are edited there |
| [b6.py](menu-7th-move-2026-12-24/b6.py) | step 3: whole party cast down to 0 HP in the menu (Geno Flash on HP 1 each), then leave, walk, start a fight. usage: b6.py TAG |
| [b7.py](menu-7th-move-2026-12-24/b7.py) | what does an enemy hit do to a member who starts the fight at 0 HP? control: everyone at 1 HP. usage: b7.py TAG 0/1 rounds [key] |
| [b8.py](menu-7th-move-2026-12-24/b8.py) | wide check: all of WRAM, BW-RAM and I-RAM after leaving the menu, attack move against Therapy (a legal heal) with the same presses |
| [mb.py](menu-7th-move-2026-12-24/mb.py) | FORCED (moves, HP, FP edited in the main pause menu, Equip already opened and closed so 7E:2A06 = 0). Peach casts her 7th move. |

## fp-battle-2026-12-24
Notes: [NOTES.md](fp-battle-2026-12-24/NOTES.md)

| File | What it does, in its own words |
|---|---|
| [fp4.py](fp-battle-2026-12-24/fp4.py) | FORCED (moves, FP, HP edited in the field, long before the fight). usage: fp4.py TAG case... case = FP or FPc (control: no Poison Gas, Shocker is 6th on page 1) |
| [learn.py](fp-battle-2026-12-24/learn.py) | lowest level at which a page 2 move costs less than the page 1 move in its row (code + ROM tables only) |
| [use254.py](fp-battle-2026-12-24/use254.py) | FORCED (moves, FP, HP edited in the field, long before the fight). usage: fp4.py TAG case... case = FP or FPc (control: no Poison Gas, Shocker is 6th on page 1) |
| [use254c.py](fp-battle-2026-12-24/use254c.py) | FORCED (moves, FP, HP edited in the field, long before the fight). usage: fp4.py TAG case... case = FP or FPc (control: no Poison Gas, Shocker is 6th on page 1) |

## smrpg-hunt-bd
| File | What it does, in its own words |
|---|---|
| [hl.py](smrpg-hunt-bd/hl.py) | walk each command handler in the ROM with M/X tracking; report every way $60 changes before it goes back to the main loop |

No description inside, mostly helpers: `walkbd.py`.

## smrpg-star-swap
Notes: [INPUTS.md](smrpg-star-swap/INPUTS.md)

| File | What it does, in its own words |
|---|---|
| [bot.py](smrpg-star-swap/bot.py) | bot.py : input generators. Each yields (buttons, frames). NormalBot plays like a person; the others are odd on purpose. |
| [check.py](smrpg-star-swap/check.py) | replays INPUTS.md text itself, not the json |
| [replay.py](smrpg-star-swap/replay.py) | replay TAG SWAP WAIT : load save state, press ONLY the logged buttons, finish the level-up, compare. Writes no game memory. |

No description inside, mostly helpers (see the notes): `a.py`, `kill.py`, `nav.py`.
