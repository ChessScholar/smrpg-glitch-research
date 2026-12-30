# Small test scripts from early December (BizHawk, JP ROM)

Each file asks one question; the first comment says which. "Edited" means the test changed memory, so its result is FORCED at best.

They need the helper functions of the BizHawk bot (`core.lua`: `ls` load state, `fa` advance frames, `press`, `pos`, `room`, `objects`, `controllable`, `walk_to`, `flag`, `has_state`, `in_battle`, `pad`, `ss`, `out`, `appendf`, and the folder `BASE`) and its save states (`ckpt_005` and so on). The helper file is [scripts/bot/core.lua](../../bot/core.lua). The save states are not here, so you have to make your own. See [scripts/bot](../../bot/README.md) for the bot itself.

Results: [kero pipe dead end](../../../docs/early-warps/kero-sewers-pipe-dead-end.md) and [closed ideas](../../../docs/general/closed-ideas.md).

| File | Question | Kind |
|---|---|---|
| [stand-on-npc-height](stand-on-npc-height.lua) | How high Mario stands on an NPC, and his jump from there (rooms 189, 16) | edited position |
| [invisible-toad-moved](invisible-toad-moved.lua) | Can an invisible NPC be talked to when it is moved to open floor | edited position |
| [invisible-toad-talk-grid](invisible-toad-talk-grid.lua) | Tries to talk to the invisible Pipehouse Toad from a grid of spots | edited position |
| [marios-pad-intro-timing-2](marios-pad-intro-timing-2.lua) | Mario's Pad intro: usual way against hitting the save block yourself | buttons only |
| [stand-on-save-block-height](stand-on-save-block-height.lua) | Height on a save block and on a Toad, and the jump from there | buttons only |
| [world-map-previous-location](world-map-previous-location.lua) | Reads the "previous location" byte in many states | reads only |
| [jump-height-inputs](jump-height-inputs.lua) | Does any button pattern give more than the normal 45 px jump | buttons only |
| [menu-during-jump](menu-during-jump.lua) | X menu during a jump: does the jump go on, restart or hover | buttons only |
| [kero-301-explore](kero-301-explore.lua) | Search in Kero Sewers room 301 for a way onto the pipe pillar | buttons only |
| [kero-301-from-save-block](kero-301-from-save-block.lua) | Can Mario reach the pipe from the save block | buttons only |
| [kero-301-chest-as-step](kero-301-chest-as-step.lua) | Using the chest as a step to the pillar | buttons only, last part edited |
| [kero-301-bob-and-chest](kero-301-bob-and-chest.lua) | Bobbing cycle of chest and save block, chest as a step | buttons only |
| [kero-301-star-platform](kero-301-star-platform.lua) | Is the save block a platform while a Super Star runs | edited star flag |
| [kero-301-star-pillar](kero-301-star-pillar.lua) | From the save block to the pillar and pipe with a star | edited star flag |
| [kero-carry-star-to-301](kero-carry-star-to-301.lua) | Carrying a real star from room 59 back to room 301 | buttons only |
| [kero-301-boo-in-midair](kero-301-boo-in-midair.lua) | What happens after a Boo touches Mario in mid-air | part A buttons only, part B edited star flag |
| [kero-301-after-boo-battle](kero-301-after-boo-battle.lua) | Steering Mario after that battle | buttons only |
