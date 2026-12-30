# Open questions

Where a fresh pair of eyes helps most. JP 1.0, addresses in hex. Each entry says what we know, so you can skip what was already tried. Have an answer, a better question or a reason why one of these is wrong? Open an issue.

## 1. Can Mario hit the save box at the same height every time?
**Why it matters:** this is the biggest loss for doing Swap by hand with one Reset. With equal heights a try hits 1 in 99, without 1 in 690. (Reading the save file and repairing near misses gets around it, but needs a flash cart: [steps](docs/by-hand/steps-read-the-save-file.md).)
- The box bobs in a 64-frame loop (event 80, movement 120, the same at all 42 boxes). Its height goes into save byte 3D4, 45 (lowest, 3 frames in a row) to BB.
- The B press has to be new. Holding it through the load does nothing. At Mario's Pad, presses before frame 224 after picking the file are ignored.
- A B press while the X menu fades out **is** stored, and Mario jumps on the first free frame.
- **Question:** is there any stored press, script or lag that always lets go at the same point of the loop? [Notes](docs/camera-and-box/box-height.md)

## 2. Can the Swap window be wider than 0.32 ms?
**The goal now:** a setup a person can do with a Reset window of **at least 1.5 ms**, without reading the save file off the cartridge. This is the question we want help with most.
- The cut has to land after the party (3C2-3C7) and before the Swap flag (byte 452, bit 2). That is 144 bytes at most.
- Event 1331, where Bowser joins, also changes bytes 3C2, 3C6 and 443. That leaves one run of 125 bytes with the right total.
- Only saves that already existed were searched. **Not searched:** saves made on purpose, with an extra fight, flag, item or level.
- **Question:** is there an after-Bowser save where the Swap flag stays on and the party is smaller or the changed bytes cancel out? [Notes](docs/save-cut/ruled-out.md)

## 3. Can the save copy be slowed down?
- One block move (MVN at C3:4C16), 52 master clocks a byte, interrupts off. The save menu runs one HDMA channel. All 8 would stretch the window to 0.48-0.55 ms (calculated).
- **Question:** can anything carry extra HDMA or DMA, or a different speed setting, into the save menu?

## 4. Is there another writer of the Swap flag ($7062 bit 2)?
- All 4,096 event scripts and 1,024 movement scripts were read: only event 1331 sets it.
- Not fully ruled out: a write through a computed pointer in banks C1-C3, most fight handlers of the SA-1, the sprite copy at C0:AADB, some jump tables.
- Object commands 10-13 (C0:3ECF) have no limit on the object number. Object 38 (hex) writes on $7062, and that worked FORCED. The largest number found in a script before Bowser is smaller. [Notes](docs/swap-without-reset/README.md)

## 5. Can Geno's floor trigger be passed? (room 232, event 2448)
- If Geno never joins, Bowser joins third with Swap on, and no Reset is needed.
- The trigger is 56 px tall and one tile wide. Mario's jump reaches 45 px.
- **Question:** any way to gain about 12 px, to move more than one tile in a frame, or to walk while a script runs?

## 6. ACE: can the bytes be set with buttons?
- The endless Swap cursor trades 128-byte blocks at 7E:FA80 + 80 x spot. When the menu closes, 20 bytes go to a place picked by a number that is never checked. With number 66 they land on the jump at 7E:0008 that runs every frame. With edited memory our code then ran.
- **Needed:** a block in reach with 66 at byte 1 and a jump at +20, both set by normal play. Not found in 13 walked places and 510 loaded rooms.
- **Not searched:** the debug room, which the credits TAS does reach, battle memory changing mid-fight, and the X menu right after C0:07CB or C0:07FB. [Notes](docs/ace/README.md)

## 7. A contradiction we never settled
The log says the room table at 7E:3000 is reloaded on every arrival from the world map (4 of 4). The Factory and credits routes need changes in that table to survive map trips, and both routes work. One of the two is wrong or has a condition we missed.

## 8. Real hardware
- What does a **never-used save slot** hold on an original cartridge? The fastest TAS movies need all FF. The closest real reading is a jumble. [Notes](docs/hardware/README.md)
- Can the save file be read from a flash cart, and put back, while the game sits on file select? The best by-hand setup depends on it. [Steps](docs/by-hand/steps-read-the-save-file.md)
- Does a Reset damage the byte being written?
- Does the emulator's Reset timing match a console? Three hits by hand fit it so far.

## 9. Results that need someone to try to break them
In this order: Attack Scarf on Bowser, Swap from 015 alone (one Reset, and with the save file read in between), 015 over 012, 012 over 016, the New Game routes, the Monstro Town dupe, both Kero Sewers setups, the second Mallow, the 13:43 and 6:04 TAS movies. Use only the written steps. Report what happened even if it fails.
