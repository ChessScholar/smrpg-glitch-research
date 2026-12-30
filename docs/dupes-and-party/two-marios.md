# Two Marios in the party (JP 1.0)

Answers: does it hold, how hard is it, what is missing in the steps. **Steps: [`two-marios-steps.md`](two-marios-steps.md).**

- A party of 6 or more saves only 5 members. After loading, the 6th comes back as Mario. Bowser's scene at Booster Tower is made to play again by a Reset, so he joins twice or three times.
- REAL, TOOL-ONLY, route B: 3 of 3 full runs from preset 015, buttons and real Resets aimed by script (29.1 to 30.8 ms after A). Tries per hit: first Reset 3, 2, 8; second 7, 4, 1. HUMAN by calculation only.
- **Disproof held** 3 of 3 (Snes9x, from power-on, written steps only): tries 1, 6, 3 and 9, 2, 5. The extra Bowser is then a third Mario (party 0 0 3 2 4 0). EXP x2 with two Marios, x3 with three.
- By hand (estimate): first Reset 0.85 ms, 1 in 60 to 95; second 1.2 ms; 45 to 70 minutes for all.
- Route A (Peach joins 6th at Marrymore, no second Reset): FORCED only (edited preset 019), not checked in the disproof.
- **Left out of the written steps** (found by the disproof): the first visit to the Tower starts with a long scene, and Part 5 route B needs a save block for its first save.
- EXP is paid once per entry: with four Marios Mario got +32 or +36, the others +8 or +9 (5 of 5 fights).
- FORCED: any member who joined twice, moved to place 6 and saved, becomes a second Mario for good. **Peach is lost if she is in place 6 at the save.** FORCED: 9 members still work; slots 6 to 9 come back as Mario.
- Second Mallow: see README. Event 331 is blocked only by save byte 471 bit 6; he is outside crying again, scene 29 s.

Working folders: `smrpg-hunt-twomario`, `smrpg-disproof-twomario`, `tower-double-join-2026-12-25`.
