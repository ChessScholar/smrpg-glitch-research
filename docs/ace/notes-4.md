# Spot 235 does not hold script memory in the X menu (JP 1.0, Dec 25 2026)

## Result
DEAD: the spot 235 lead. The same mistake affects spot 236 ("story flags") in NOTES.md and NOTES-3.md.

## Why
- Script memory is copied to 7F:7000 only by C0:094F (MVN 40:2000-343F to 7F:6000). Callers: C0:0778 (battle), C0:07CB, C0:07FB.
- Opening the X menu calls C0:096C, which copies 7E:3000, I-RAM 490 and 7E:2000. It does not copy 40:2000.
- Test: $7001 = 67h and a jump at $7010 written to script memory, then swap: spot 235 held tile data (+1 = 20h). `replan/scripts/t67.py`, `s235.py`, preset 15 (and 9).
- After a battle the copy is overwritten again before the field returns (3 of 3 battles, `bt.py`).
- So the "positions" seen at spot 235 in other rooms were tile data too.
- FORCED jumps with id 66h still stand: they write the spot itself.

## Also found (useful only if a way to copy script memory there turns up)
- Script writers of $7001 (`writers.py`, events + movement scripts, JP): the only traced source of 66h/67h is the saved mine cart record, 7F:F8CD, in frames (7:15 to 7:23). Event 1640 (Moleville) leaves it in $7000 if you decline the ride. Sums of variables were not traced.
- Jump bytes: $7020 has no running timer at that point. $7010 gets positions from movement scripts 439/729 (not checked).
- Id 67h written into the spot with a jump at +10h did not run (one try, `t67b.py`); its byte layout is not mapped.

## Not checked
- The X menu after C0:07CB / 07FB, or on the world map.
- 510 forced-load rooms: 32 spots have 66h at +1, none has a jump at +20h; no spot has 67h (`both.py`).

## Short version
- DEAD (JP 1.0, code + test, Dec 25): own code via swap spot 235 or 236 from script memory or story flags. The X menu never copies them there (only battle code C0:094F does, and it is overwritten after). smrpg-hunt-ace\NOTES-4.md, preset 15.
- FORCED only (JP 1.0): the swap jump into planted code still works with id 66h written into the spot (scripts\t3.py). No buttons-only source for the bytes found (510 forced-load rooms: 32 ids, 0 with a jump). Park ACE.
