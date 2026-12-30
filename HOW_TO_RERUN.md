# How to repeat a result

## 1. Check your ROM
Use your own copy. Everything here is for the Japanese version 1.0, without a copier header (4 MB).

| Version | Checksum |
|---|---|
| **JP 1.0** ("Super Mario RPG (Japan)") | SHA-1 `A9CD97041C4F8ACF135D1FFB0A172748B5B976DE`, MD5 `59483feb9eb20207e3241e005fbdde7e` |
| US (used for some older notes) | MD5 `3d992342200e136c671d226e39f0aecc` |

Windows: `certutil -hashfile yourfile.sfc SHA1`

## 2. Emulator
- **BizHawk 2.11.1** with the core **SubBSNESv115+**. This is the only emulator we used that can press Reset inside a frame (the "Reset Instruction" column).
- Use a **separate BizHawk copy with its own save folder**. Playing a movie overwrites the save file in that copy.
- Turn rewind off if you run several copies.
- Headless Snes9x was used for fast tests from save states.

## 3. Play a movie
File, Movie, Play Movie. The movies are in [movies/](movies/README.md), with what must be in the save slots at power-on. After any change to a movie, find the Reset Instruction number again: [how](docs/tas/reset-instruction-numbers.md).

## 4. Check two saves without an emulator
```
python tools/cut_window.py NEW.srm:SLOT OLD.srm:SLOT
```
It lists every cut that gives a file that loads, how long the window is, and what the mixed file holds. It was checked against four known pairs and gave the same counts as the emulator tests: 125 (015 alone), 756 (both Kero Sewers setups) and 769 (015 over 012).

The rule it uses: bytes 000-7FB added up, plus the 16-bit value at 7FC-7FD, must equal FFFF (hex).

## 5. Do it by hand
Step lists are in [docs/by-hand/](docs/by-hand/README.md). Train the rhythm with [tools/reset-practice.html](tools/reset-practice.html) (download it, open it in Chrome or Edge). Aim for about 37 ms between A and Reset.

## The numbered practice saves
Many tests start from numbered practice saves such as 015. They are **not in this repository**. A step list from a New Game that needs none of them: [steps-new-game.md](docs/by-hand/steps-new-game.md).

## 6. Run the test scripts
[scripts/README.md](scripts/README.md) says what runs right away and how to build the work folder for the rest.
