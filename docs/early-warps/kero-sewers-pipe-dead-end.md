# Kero Sewers pipe -> Land's End tunnel (2026-12-05): dead end

Verdict: the pipe on the pillar in Kero room 301 can be reached, but it leads only to a sealed pit in room 401. The tunnel works one way only: Land's End -> Kero. There is no skip here.

## How the pipe is reached
These steps were verified in BizHawk on the JP bot ROM. The proof run set $7076.0 (the Super Star flag) with a test-only poke.
- The save block in room 301 (obj 0x16, NPC 509) bobs between z 164 and 171 on a 64-frame cycle, spending 13 frames at each end. Mario rides it, standing at z 180-187.
- While the Super Star is active ($7076.0 on), save block event 80 returns straight away, so the block acts as a platform.
- From the block's north edge (land on it, then walk up 16 frames to y 819), jump up at the high phase (z 187). Mario lands on the pillar (z 224).
- From the pillar landing (261,805,224), jump up holding the direction for 2 frames. Mario stands on the pipe top (264,803,240). Tap Down and he enters room 401.
- Pipe fields call s66. It needs Down tapped while Mario stands on the pipe, and $707C.0 must be on.

## Why it is useless
- Room 401's arrival point (29,35) drops Mario into a floor-0 pocket. A static breadth-first search from there reaches 54 cells, all at floor 0. The exit (26.5,80,z4) is on floor 4 (64 px), and the highest jump is 45 px.
- The only way out of the pocket is the trampoline (event 1582) back to Kero 301. A Shy Guy in the pocket says "dead end, turn back".

## Side results
- Chests bob too: room 301 k7 at z 206-210 and k8 at z 270-274, on a 54-frame cycle. The k7 top is at least 222, while the jump peak from the ledge is 221, so k7 is not a step.
- Opening the X menu during a jump freezes Mario. Closing it resumes the same arc. A menu opened while rising turns the rise into a fall, so the menu gives no extra height.
- The apparent "post-battle teleport" was a Game Over followed by Continue (the save-load drop onto the save block).
- Re-entering Kero from the world map resets the water to high (s3135 -> 20107C clears $7055.1).
- Scan of every room for Super Star + bobbing save block (stand height z*16+27, reach +45): gains appear only in room 301 (the dead end) and room 132 (a decorative ridge with no exits).
- Several rooms cut a carried star short by writing $7022: 206, 130/288 (field event), 133/135, 424/426/428 and 437.
- Whether the star survives a Kero room change (StopBackgroundEvent in s3135) is untested.

Test scripts: `scripts/lua/probes/` (files starting with kero).
