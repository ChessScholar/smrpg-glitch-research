# Super Mario RPG (SNES) glitch research

Exploits, dupes, wrong warps, TAS movies and arbitrary code execution (ACE) research for **Super Mario RPG, Japanese version 1.0**. Everything is shared so the community can check it, repeat it and take it further. Dead ends are included on purpose.

**You can help even without running anything:** read [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) and [open an issue](../../issues) with an idea, a correction or a better question.

## The main trick: cutting a save
The game copies a save into its slot from front to back, once, with no "unfinished" mark. Press the console's **Reset** button during that copy and the slot holds the new save in front and the old save behind it. The file loads if its byte total still fits. Choosing the two saves decides what gets mixed: items from one, story flags from the other. Details: [how a cut works](docs/save-cut/how-a-cut-works.md).

## What works
| Result | Window | Status |
|---|---|---|
| Second Super Suit (item dupe) in Monstro Town | 2.5 ms | Done by hand once on an **original cartridge**, under 10 tries. [Notes](docs/dupes-and-party/monstro-town.md) |
| Swap screen (いれかえ) without Bowser. With 3 or fewer members its cursor never stops and edits memory | 0.32 ms | REAL in emulators. 1 in 111 with human-like timing, or 93 tries on average if the save file is read in between. **No console hit yet.** [How it works](docs/save-cut/README.md), [by hand](docs/by-hand/README.md) |
| Smithy's Factory with level 1 Mario, 6:04 after power-on | one instruction | TAS only. [Notes](docs/tas/factory-6min.md) |
| Credits in **13:43.6**, slots 1 and 2 never used, parts of the opening by the TASer 0xwas | one instruction, twice | TAS only, played 3 of 3, not checked separately. [Movie](movies/README.md) |
| Credits in 58:12.6 with no saved games in any slot | exact instructions | TAS only, held a separate check. [Notes](docs/tas/credits-58min.md) |
| Two Marios in the party | 0.85 ms, then 1.2 ms | REAL in emulators, held a separate check. [Notes](docs/dupes-and-party/two-marios.md) |
| Attack Scarf on Bowser | needs Swap | REAL in emulators, not checked separately. [Notes](docs/dupes-and-party/attack-scarf.md) |
| Running our own code (ACE) | | **FORCED only.** Works with edited memory, no buttons-only way found. [Notes](docs/ace/README.md) |

## Where things are
| Folder | What |
|---|---|
| [docs/](docs/INDEX.md) | Short notes per topic. Start with the README of a topic |
| [findings/](findings/INDEX.md) | The full log, split by topic, dead ends included |
| [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) | What we are stuck on |
| [HOW_TO_RERUN.md](HOW_TO_RERUN.md) | ROM version and checksum, emulator, how to repeat a result |
| [tools/](tools/) | Small stand-alone tools: a cut calculator for two saves, a Reset practice page |
| [scripts/](scripts/README.md) | About 750 test scripts (Python and Lua), sorted by topic, with one line each |
| [movies/](movies/README.md) | TAS movies for BizHawk |

## How to read the labels
| Label | Meaning |
|---|---|
| IDEA | not tested |
| FORCED | needed edited memory or an edited file |
| REAL | buttons and Reset only, from a normal save, 3 times in a row |
| DEAD | **that exact version** was ruled out by code or a test. A new angle can reopen it |
| HUMAN / TOOL-ONLY | a person can do it / it needs an emulator's exact input |
| calculated / measured | worked out on paper / seen in a run |

**Many REAL results have not been checked by a separate run yet.** Each note says so. Please try to prove them wrong.

## Words used here
- **Old save:** already in the slot, being saved over. **New save:** the game being played.
- **Cut at 3C7:** the first 3C7 (hex) bytes are new, the rest is old. **Stopping points** (also "cuts" or "good Reset moments"): how many neighbouring cuts work. Each is about 2.57 microseconds.
- **Swap:** the party command いれかえ, last line of the top right box in the X menu. Bowser joining turns it on.
- **Box height:** how high the bobbing save box is when Mario hits it. It is stored in the save (byte 3D4), so it changes the total.
- **015, 016 ...:** practice saves, numbered in story order. 015 is Mario, Mallow and Geno before Booster Tower, 016 is just after Bowser joined.
- **"Working folder":** the folder where a test was run. It has the same name in [scripts/](scripts/README.md), inside its topic.

## Who made this
ChessScholar runs the project and does the console tests. Most results were tested in emulators only and may contain mistakes, so double-check before you build on one. Thanks to the TASer **0xwas** for a faster TAS opening and Bowser fight.

**Not included:** the game ROM or pieces of it, emulators, and other people's tools. Bring your own copy of the game. Super Mario RPG belongs to Nintendo and Square Enix; this is a fan project without any link to them.

## Licence
Use it, change it and share it. Just name **ChessScholar** and link to this repository.
- Scripts, tools and code: [MIT](LICENSE).
- Notes, guides and TAS movies: [CC BY 4.0](LICENSE-NOTES.txt).
- Not covered: the game itself, including the game graphics in the screenshots, belongs to Nintendo and Square Enix.
