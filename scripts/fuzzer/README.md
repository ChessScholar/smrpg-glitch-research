# Random button testing: scripts

What came out: the log [findings/fuzzer.md](../../findings/fuzzer.md). How to run these: [../README.md](../README.md).

Throws random and odd inputs at the game in headless Snes9x and reports impossible results. Each hit is replayed from its exact inputs.

| File | What it does, in its own words |
|---|---|
| [bot.py](smrpg-glitch-fuzzer/bot.py) | bot.py : input generators. Each yields (buttons, frames). NormalBot plays like a person; the others are odd on purpose. |
| [chain.py](smrpg-glitch-fuzzer/chain.py) | chain.py HIT.json OUT.json : joins the after-fight inputs to a hit's inputs, so it replays from the plain practice save. |
| [checks.py](smrpg-glitch-fuzzer/checks.py) | checks.py : the oracle. Watch.step() is called after EVERY emulated frame; hits are (rule, detail). HARD rules are meant to be impossible in normal play. SOFT rules ... |
| [explore.py](smrpg-glitch-fuzzer/explore.py) | explore.py ROM STATE SEED SECONDS [menu/wild] [--tag T] : novelty-guided fuzz. Keeps a save state for every new situation (menu cursors + FP, or room + position) ... |
| [mkafter.py](smrpg-glitch-fuzzer/mkafter.py) | mkafter.py ROM first last step : for every save, plays the normal bot until a fight is over and someone is hurt, then saves a state + input log. Same rule for every ... |
| [mkbattle.py](smrpg-glitch-fuzzer/mkbattle.py) | mkbattle.py ROM first last step [seeds] [limit] : for every save, plays the normal bot until a fight starts, then saves one state for each party member's first command ... |
| [mkhurt.py](smrpg-glitch-fuzzer/mkhurt.py) | mkhurt.py ROM SAVE SEED : reach a 'someone is hurt, back in the field' state by buttons only (normal bot). Saves state + full input log. |
| [mklate.py](smrpg-glitch-fuzzer/mklate.py) | mklate.py ROM PART PARTS [seeds=2] [limit=9000] : from the fight states of mkbattle.py, plays on with a player who likes specials and saves later turns: 'fp' = 7 FP or ... |
| [mknear.py](smrpg-glitch-fuzzer/mknear.py) | mknear.py ROM : button-only start states part-way along the FP wrap route. A = Equip opened and closed, B = also in Special with Peach picked. |
| [mkrooms.py](smrpg-glitch-fuzzer/mkrooms.py) | mkrooms.py ANALYSIS_DIR : allowed room-to-room moves from the ROM's exits and event warps -> rooms.json |
| [mkstates.py](smrpg-glitch-fuzzer/mkstates.py) | mkstates.py ROMTAG first last step : boot practice saves (copied into emulated memory only) and store save states. |
| [recipe.py](smrpg-glitch-fuzzer/recipe.py) | recipe.py ROM : hand-written FP wrap steps, full chain from the plain save state (normal-bot fight, then menu). |
| [replay.py](smrpg-glitch-fuzzer/replay.py) | replay.py FILE.json [times] [--shot PNG] : replays a hit's exact inputs from its save state with the checks on. |
| [run.py](smrpg-glitch-fuzzer/run.py) | run.py ROM BOT SEEDS FRAMES STATES [--cold FILE] [--make-cold FILE] [--tag NAME] [--keep-going] Plays FRAMES frames per state and seed. Prints hits; writes ... |
| [selftest.py](smrpg-glitch-fuzzer/selftest.py) | selftest.py ROM : forces one fault at a time by memory edit and shows which rule fires. Every hard rule must fire, and 'nothing forced' must stay quiet. |
| [sweep.py](smrpg-glitch-fuzzer/sweep.py) | sweep.py ROM SEED SECONDS [--states a,b,..] [--ep FRAMES] [--all] : menu fuzz from automatically built menu states. For every after-fight state (--all adds the 55 plain ... |
| [sweepb.py](smrpg-glitch-fuzzer/sweepb.py) | sweepb.py ROM SEED SECONDS [--states a,b,..] [--ep FRAMES] : battle menu fuzz from automatically built menu states. Bases are the fight states of mkbattle.py (each party ... |
