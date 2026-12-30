# What to do with a Swap file: Factory and ending (JP 1.0)

Answers: which presses lead from the Moleville inn to Smithy's Factory or to THE END.
Both routes start from the 015 over 016 file (Mario, Mallow, Geno, Swap on), loaded in the Moleville inn.

## How sure
| Route | Status |
|---|---|
| Factory | REAL, TOOL-ONLY because of the Reset, held a disproof check (3 of 3 from power-on with the longer list, and 3 of 3 from 009 over 015). The 279-press list below: 3 of 3 from the rebuilt card. Fights and the end of the Factory not tested |
| Ending from Tadpole Pond | NOT REAL YET. 3 of 3 from a rebuilt card in Snes9x. Check from a real Reset PAUSED. No console |

## Counting
- The hand vanishes once every 16 presses. From the top: presses 14, 30, 46, 62 and so on. Counting how often it vanishes is easier than counting to 171.
- A half cut off hand at the edge does not count as vanished. The height shows an error of one or two, not of 16.
- Wrong count noticed before the last A of a swap: nothing has happened, just move on to the right place.
- X does nothing right at the door: step away and wait a second.

## Route 1: Smithy's Factory, 279 counted presses
In the inn room with the save box (the numbers only work there):
1. X. Down 6 times to いれかえ (Swap, last line). A.
2. Right once. **Down 171** (vanishes 10 times, then 13 more). Right place: beside Mallow's HP.
3. Left, A.
4. Right, **Down 51** (stop when the hand vanishes for the 4th time). A. Mallow's picture disappears.
5. **Down 5** (hand half cut off at the bottom). Left, A.
6. Right, **Up 52** (vanishes 3 times, then 15 more; beside Mario's LV). A. B, B.
7. Leave inn and town. Map: Right, A, Right, A = Rose Town (ローズタウン). Walk straight back out.
8. Map: Right, Up, Right, Right, Right, A, Up, Left, Up, A = Vista Hill (クッパ城の見える丘). Up: Mario must move to Bowser's Keep (クッパ城). If not, the first swap was wrong.
9. A to enter, talk, walk straight back out. Map: Up. 武器世界へ = Factory. If Mario doesn't move, the second swap was wrong. A.
Saving, power off and loading keep the way open. The older list (224 + 55 + 58 + 52 = 389 presses) does the same.

**Miscounts tested (11):** Mario can't move after the menu = step 2 or 4 one short, reset. Sent to another place = step 2 one too many, reset. Everything normal but Up at Vista Hill does nothing = do steps 1-6 again. Bag and party never changed. Don't save after a freeze or a surprise warp.

## Route 2: straight to the ending, 725 counted presses and one exact press
Start from the clean file, not after route 1.
1. Moleville mine entrance, first room. X, Down 6, A, Right, **Down 209** (13 times, then 3), Left, A, Right, **Up 41** (3 times, then 6), A. Mallow's picture disappears. B, B.
2. Leave. Map: Right, A, Right, Right, Up, Right, Right, A = Kero Sewers (キノケロ水路). Arrive, walk back out.
3. Map: Left, Left, Down, A = Rose Way (ケローズ), first room. X, Down 6, A, Right, **Down 210** (13, then 4), Left, A, Right, **Up 42** (3, then 6), A. Mallow's picture stays. B, B.
4. Map: Up, Right, Right, A = Kero Sewers again, walk back out. The room number is ready.
5. Back to Moleville (Left, Left, Down, Left, Left, Left, A) and save at the inn as a second file. The preparation stays in the save, so the last part can be repeated.
6. From Moleville: Right, A, Right, Right, Up, A = Tadpole Pond (ケロケロ湖). Walk right to the next screen (メロディ・ベイ, Melody Bay).
7. When the second screen appears, let go of everything. Press X at one of these moments after the picture starts to appear: **0.83 s (50 frames), 1.30 s (78), 1.90 s (114), 2.36 s (142)**. Each is one frame long and repeats every 64 frames. A blind press hits 2 times in 64. Emulator times, a console could differ by a frame or so.
8. Down 6, A, Right, **Down 154** (9, then 12), Left, A, Right, **Down 69** (5, then 1; beside Mario's LV). A, B, B. The ending starts and runs to THE END.
Nothing happens (33 of 64 moments): go back one screen and repeat from step 7. Some other room (29 of 64): reset and load.

**Why it works:** spots 210 with 171 and 211 with 171 plus two Kero Sewers visits build a room number in the story flags; 155 with 226 makes the game load it. X must be pressed while $30CE = 8C.

## Ideas on paper, not played
- Smithy fight with two swaps, buttons only. FORCED: spot 226 went straight to the Smithy fight once, to THE END once.
- An ending route with fewer presses and a longer walk through Booster Tower.
- Ending route with Mario, Mallow, Bowser: started Dec 25, no result posted.
- The first ending route (Mushroom Kingdom, Booster Pass, Kero Sewers, Tadpole Pond) was DROPPED: it needs FF in one unused place of the cartridge memory.

