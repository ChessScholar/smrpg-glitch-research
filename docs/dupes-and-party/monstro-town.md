# Second Super Suit in Monstro Town (JP 1.0)

Answers: how to do it, what each outcome means, how it was tested.

## Idea
In room 144 the hole (event 2078) opens the save menu by itself: hold Up, Mario drops in, gets thrown back, menu opens. No jump, no box height. Slot 1 = before the jump fan's gifts (215 coins). Slot 2 = after both gifts, 515 coins, with 1 Sleepy Bomb and 3 Fire Bombs sold so both save totals match. Load slot 2, hold Up, choose slot 1, A, then Reset about 36 ms later.

Pictures: [places](../../images/monstro_places.png), [the small room](../../images/monstro_small_room.png), [outcomes](../../images/monstro_outcomes.png).

## Outcomes
| You see | Meaning | Do |
|---|---|---|
| slot 1 has 215 coins | too early | try again |
| slot 1 empty | inside the save but the total doesn't fit | copy slot 3 back to slot 1, try again |
| 515 coins and the fan gives both gifts again | **hit** | |
| 515 coins, no gifts | too late | copy slot 3 back, try again |

## Same camera
Out of the small room beside the hole (10B) with only Down + Left held into the hole, until the save menu opens: same camera in 104 of 104 saves, run or walk (a later check: 19 of 19). Otherwise the window drops from 2.52 to 2.08 ms. The trip to the overworld map isn't needed; it changes bytes 432, 49D, 4CE, so do it for both files or neither.

## Any bag (216 or more coins)
1. Before the first save buy トゲワンワン (Spiked Link) first and リフレッシュオール (Freshen Up) last.
2. After the two gifts: sell both, buy both, sell both, then save the second file. Coins end equal, totals match.
3. A round costs 144 coins and gives a second scarf that sells for 750. Next round: load the hit from slot 1, save the new gifts in slot 4.
15 of 15 other bags fit (FORCED bags, Snes9x), 996 to 1,024 stopping points each.
A third suit in one go: the file with 2 suits is new, the old one must be from before the gifts.

## Measured
Random Resets: 5 ms spread 184 of 1,325; 10 ms 116 of 1,345; 20 ms 61 of 1,399. Rounds from power-on hit on tries 1, 5, 34. No disproof run.
Console: ChessScholar, Dec 26 2026, original cartridge, under 10 tries. Video https://www.twitch.tv/videos/2969148626 (Reset at 0:46, two suits and two scarves at 1:22). HUMAN, 1 hit, not 3 in a row.

