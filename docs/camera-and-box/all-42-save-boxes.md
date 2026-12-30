# Same camera at every save box (Super Mario RPG, JP 1.0)

Every setup only uses Up, Down, Left and Right. Tested in emulators only, not on a console yet. A second, separate check covered 27 of the 42 boxes and Monstro Town (Dec 26). Changes from that check are marked **NEW**.

1. **Start:** jump into the box, then leave the save menu with B. Mario lands on the same spot each time. **NEW:** wait until he has landed before you press a direction, or he can touch the box again.
2. **Hold** each direction in the list until Mario stops walking. Walk, don't hold Y.
3. **Jump:** keep holding the last direction shown and press B just after the box starts to come down. **NEW:** aim for about 5 frames after. Anything from 3 frames before to 10 frames after is fine. One frame earlier than that is wrong in Forest Maze and the Rose Town inn. Three boxes have a different moment, marked with *.

"Out" means keep holding until Mario leaves the room, "back in" means walk back the way he came. **NEW:** after a door, wait for the picture before you press the next direction.

| Save box | Hold | Jump with | Same camera in tests |
|---|---|---|---|
| Mushroom Kingdom inn (before Croco) | Right, Up, Left | Up + B | 14 of 14 |
| Mushroom Kingdom inn (during Mack) | Right, Up, Down, Up | Up + B | 16 of 16 |
| Mushroom Kingdom inn (later visits) | Right, Up, Left | Up + B | 14 of 14 |
| Mushroom Castle, Toadstool's room | Right, Left, Up | Up + B | 14 of 14 |
| Bandit's Way | Down, Up, Down | Left + B | 29 of 46, something got in the way in 17, most likely enemies |
| Kero Sewers entrance | Right, Up, Left | Up + B | 16 of 16 |
| Kero Sewers before Belome | Right, Left, Up, Down (beat the three ghosts first) | Left + B | 20 of 20 |
| Midas River | Right, Up, Left, Up, Down, Left, Up, Right | Right + B | 44 of 44 |
| Tadpole Pond | Down, Right, Up, Right, Down | Right + B | 12 of 12 |
| Rose Town inn, upstairs (during Bowyer) | Down, Left, Up | Up + B | 14 of 14 |
| Rose Town inn, upstairs (later visits) | Down, Left, Up | Up + B | 14 of 14 |
| Forest Maze | Right, Up (out the exit), Down (back in), Down, Left | Left + B | 12 of 12 |
| Mario's Pad | Up, Left, Down, Up | Right + B | 16 of 16 |
| Yo'ster Isle | Right, Up, Down, Up | Right + B | 14 of 14 |
| Moleville inn | Down (out the door), Up (back in), short tap Up (**NEW:** at most 21 frames, about a third of a second), Left, Up, Right | Right + B | 12 of 13 |
| Moleville Mines, Bob-omb room | Left, Down, Up, Right, Up, Down, Left, Down | Down + B | 14 of 14 |
| Booster Tower, three yellow platforms | Right, Up, Left, Right | Up + B | 14 of 14 |
| Booster Tower, small room | Left, Up (out the back door), Down (back in), Down | Down + B* | 40 of 40 |
| Marrymore inn | Left, Up | Right + B | 14 of 14 |
| Marrymore Chapel | Left, Up, Left, Right, Up, Right, Up | Left + B | 31 of 34 |
| Seaside Town inn (during Yaridovich) | Right, Down, Up, Left | Up + B | 14 of 14 |
| Seaside Town inn (later visits) | Right, Up, Down, Up, Left | Up + B | 14 of 14 |
| Sea | Right, Left, Down, Up | Left + B | 14 of 14 |
| Sunken Ship, near the entrance | Down, Right, Up | Left + B | 14 of 14 |
| Sunken Ship, crates and green switches | Right (out the door), Left (back in), Left again and let go in front of the crates before you reach the box (**NEW:** if you let go under the box, the save still works but the camera is wrong), Up into the corner | Up + B* | 48 of 48 |
| Sunken Ship, Hidon's room | Right, Up | Down + B | 14 of 14 |
| Land's End, first area | Right, Down, Up | Left + B | 14 of 14 |
| Land's End, rotating flowers | Right, Left, Up, Down, Up | Left + B | 14 of 14 |
| Land's End desert | Down, Left, Down, Up, Right | Right + B | 16 of 16 |
| Bean Valley, piranha pipes | Right, Left | Up + B | 14 of 14 |
| Nimbus Land inn | Down, Right (out the door), Left (back in), Up | Left + B | 28 of 28 |
| Nimbus Castle, right of the four-way path | Right, Up, Left | Up + B | 14 of 14 |
| Nimbus Castle, Room Key 1 room | Left (out), Right (back in), Right, Up, Left | Up + B | 28 of 28 |
| Nimbus Castle, path after the throne room | Down (out), Left (back in), Left, Up | Right + B | 29 of 29 |
| Barrel Volcano, first box | Right, Up, Left, Up, Right, Down | Left + B | 14 of 14 |
| Barrel Volcano, after Hino Mart | Left, Down, Up | Right + B | 14 of 14 |
| Bowser's Keep, Croco's shop | Right, Up, Down, Left, Right, Down, Up | Left + B | 14 of 14 |
| Bowser's Keep, tall room | Left, Up, Left, Down, Up | Left + B | 14 of 14 |
| Smithy's Factory, first area | Right, Down, Left, Right, Up | Up + B | 14 of 14 |
| Smithy's Factory, area 5 | Left, Up, Down | Down + B | 12 of 12 |
| Smithy's Factory, area 14 | Left, Up, Down | Down + B | 12 of 12 |
| Factory Grounds | Right, Up, Down, Left | Left + B* | 20 of 20 |

**\* Different jump moment**

- Booster Tower, small room: **NEW:** press B while the box is still rising, about 10 frames before it comes down. 17 to 4 frames before works. At its highest point is already too late, and the camera is then 1 pixel off.
- Sunken Ship, crates and green switches: press B when the box has just started to come down (not earlier).
- Factory Grounds: press B when the box reaches its highest point (at most 10 frames before it comes down).

**NEW: Monstro Town hole (the Super Suit trick)**

- Keep Down + Left held from inside the small room, through the door, until the save menu opens. 19 of 19 saves had the same camera.
- If you let go at the door, press both together again (17 of 17). Down even 1 frame before Left changes the camera. Left first was fine up to 3 frames when walking, but not when running.
- A save made straight from the door and a save made after loading and holding Up do not have the same camera. Make both files the same way.

**Good to know**

- **NEW:** the same camera is not yet the same save total. The height of the box when Mario hits it counts too, and it takes 9 different values inside the jump window. Pressing B 4, 5 or 6 frames after the box starts to come down gives the same height at most boxes (3, 4 or 5 frames in Forest Maze and Booster Tower).

- Bandit's Way: if an enemy touches Mario, start again.
- Marrymore Chapel: in 3 of 34 tries Mario missed the box. Start again if that happens.
- The room in your game can look different later in the story (people standing elsewhere). Then a setup may not fit.
- Most boxes had only 12 to 48 tries, each with random, uneven timing. A rare miss could still be there.
- For some rooms there was no real save, so Mario was put there by editing a save. The walking and the jump were buttons only.

**Camera numbers, for checking in an emulator (x / y)**

| Save box | Room | Camera |
|---|---|---|
| Mushroom Kingdom inn (before Croco) | 031 | 63 / 537 |
| Mushroom Kingdom inn (during Mack) | 1E5 | 59.94 / 538 |
| Mushroom Kingdom inn (later visits) | 1ED | 63 / 537 |
| Mushroom Castle, Toadstool's room | 148 | -46 / 369 |
| Bandit's Way | 04C | 55 / 282.94 |
| Kero Sewers entrance | 03E | 92 / 521 |
| Kero Sewers before Belome | 12D | 171 / 540.94 |
| Midas River | 043 | 560 / 127 |
| Tadpole Pond | 04A | 480 / 119.94 |
| Rose Town inn, upstairs (during Bowyer) | 05F | -43 / 204 |
| Rose Town inn, upstairs (later visits) | 060 | -43 / 204 |
| Forest Maze | 0E3 | 235 / 85.94 |
| Mario's Pad | 010 | 48 / 165 |
| Yo'ster Isle | 021 | 27.94 / 3 |
| Moleville inn | 151 | -91 / -5 |
| Moleville Mines, Bob-omb room | 120 | 565 / 720.94 |
| Booster Tower, three yellow platforms | 0C7 | 613 / 515 |
| Booster Tower, small room | 0C9 | 816 / 832.94 |
| Marrymore inn | 007 | 35.94 / 283 |
| Marrymore Chapel | 099 | 475 / -4 |
| Seaside Town inn (during Yaridovich) | 0D1 | 31 / 201 |
| Seaside Town inn (later visits) | 131 | 31 / 201 |
| Sea | 084 | 175 / 700 |
| Sunken Ship, near the entrance | 0A4 | 313.94 / -4 |
| Sunken Ship, crates and green switches | 0B0 | 494 / -16 |
| Sunken Ship, Hidon's room | 0B8 | 767.94 / 816 |
| Land's End, first area | 089 | -53 / 164 |
| Land's End, rotating flowers | 08D | -1 / 260 |
| Land's End desert | 13D | 35.94 / 27 |
| Bean Valley, piranha pipes | 0FB | 99 / 0 |
| Nimbus Land inn | 157 | 27 / 524 |
| Nimbus Castle, right of the four-way path | 070 | 511 / -23 |
| Nimbus Castle, Room Key 1 room | 19E | 799 / 489 |
| Nimbus Castle, path after the throne room | 19B | 229 / 859 |
| Barrel Volcano, first box | 16E | 313.94 / 310.94 |
| Barrel Volcano, after Hino Mart | 183 | 19.94 / 83 |
| Bowser's Keep, Croco's shop | 1C4 | 283 / 588 |
| Bowser's Keep, tall room | 1C0 | -33 / 244 |
| Smithy's Factory, first area | 1B1 | -28.06 / 601 |
| Smithy's Factory, area 5 | 0ED | 319 / 116 |
| Smithy's Factory, area 14 | 1FC | 319 / 116 |
| Factory Grounds | 1D8 | 57 / 571 |
