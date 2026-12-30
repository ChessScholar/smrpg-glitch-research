# Timing: when to press Reset, and how to practise (JP 1.0)

Answers: how many milliseconds after A, what each moment gives, how late a miss was, how to train the rhythm.
Measured in BizHawk (SubBSNES core). One frame is 16.64 ms. A console or flash cart may differ a little.

## The rhythm
- The game reads the pad once per frame, so it sees A anywhere from 0 to 16.6 ms after the press. A person can't control that part.
- **Aim for about 37 ms from A to Reset.** Anything from 30 to 45 ms is about equally good. One quick "ba-dum", two fingers rolling.
- Mostly "nothing changed": press Reset a touch later. Mostly "whole new file": a touch sooner. A mix of both means the rhythm is right.
- The spread of the gap matters most. Halving it cuts the estimate from about 130 to 90 minutes.
- Use the console's own Reset button. L+R+Start+Select can't cut a save (DEAD).
- Perfect aim every time would still only hit about 1 in 52 for the 0.32 ms window (calculated), because of the once-per-frame reading.

## What Reset does at each moment after the game reads A
Measured with 015 over 012. The whole save runs from 26.8 to 32.0 ms, 5.2 ms.
| Time | Frame | Slot being written |
|---|---|---|
| before 3.9 ms | 1st | old file, cursor still on the slot you loaded |
| 3.9 to 26.8 ms | 1st and 2nd | old file, cursor on the slot you picked |
| 26.8 to 32.0 ms | 2nd | cut: erased, or a hit if the sum fits |
| after 32.0 ms | end of the 2nd frame and later | whole new file |

| Hit window | After A |
|---|---|
| 015 over 012 (no Swap) | 27.3 to 29.3 ms |
| Swap: 015 alone, Mario's Pad, New Game | 29.26 to 29.58 ms |
| Swap: 012 and 016 | about 29.24 to 29.36 ms |

## How late was I? (after 32.0 ms file select always shows the new file, 112 of 112 Resets in frames 3 to 30)
| After A | Frame | What you see or hear | Late by |
|---|---|---|---|
| 32 to 44 ms | 2nd to 3rd | nothing new, the question is still up | 3 to 15 ms |
| 44 to 72 ms | 3rd to 5th | the save sound is sent, the question is still up | 15 to 43 ms |
| 72 to 126 ms | 5th to 8th | the "saved" text, the slot changes | 43 to 97 ms |
| 126 to 325 ms | 8th to 20th | Mario ducks | 97 to 296 ms |
| after 325 ms | 20th and later | Mario raises his hand | about 0.3 s or more |

"Late by" is measured from the 015 over 012 window. If you hear the save sound before you press Reset, it was too late. [Picture](../../images/jp_too_late_cues.png).

## Share of each result for a steady gap (015 over 012, calculated)
| Gap | Unchanged | Erased | Hit | Whole new file |
|---|---|---|---|---|
| 27 ms | 99% | 1% | 0% | 0% |
| 30 ms | 81% | 8% | 12% | 0% |
| 33 ms | 63% | 20% | 12% | 6% |
| 37 ms | 39% | 20% | 12% | 30% |
| 40 ms | 20% | 20% | 12% | 48% |
| 43 ms | 2% | 20% | 12% | 66% |
| 46 ms | 0% | 16% | 0% | 84% |
| 49 ms or more | 0% | 0% | 0% | 100% |

## The jump
- Hold Up while the file loads. Press B about 0.1 s after Mario's feet touch the floor, just as the block starts to come down from its top.
- The block bobs once every 64 frames. Its height at the hit is stored in the save (byte 3D4) and has to match for the full window.
- Music cue at the Moleville inn, after a load only: tempo 120, one beat is 30 frames. First note at frame 158 after picking the file, beats at 188, 218, 248, 278, 308. **Count the first note as 1 and press B on 6** (2.5 s later). B at frames 306 to 308 gives the lowest block. Label: IDEA, HUMAN by calculation only, worked in 1 of 1 whole emulator run with aimed Resets. It beats timing by eye only if the spread is close to 1 frame. It doesn't work after opening the X menu. A TV with sound delay shifts it.

## Practice page
[`tools/reset-practice.html`](../../tools/reset-practice.html) measures the gap between the two clicks through a microphone.
- Console off, open it in Chrome or Edge, microphone right by A, press **Start listening**. Press A, then Reset, hold both until both clicks were heard. Wait for **Ready** between tries.
- It shows the gap, average, spread, and the odds for that spread.
- Exactness, with made-up clicks only: normally within 0.4 ms, about 1.2 ms if A is a soft thud. Not tested with a real controller. It measures clicks, not when the console reads them, so the best average may not be exactly 37.
- Nobody has reported results with the page or the music cue yet.
- Another way: record both clicks with a phone and read the gap in an audio editor.

