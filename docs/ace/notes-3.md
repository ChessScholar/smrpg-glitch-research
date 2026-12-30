# Can play alone set the jump bytes? (JP 1.0, Dec 25 2026)

## Result
Not settled. No block shown to hold both bytes. One candidate left unchecked: spot 235.

## Checked
- `reach_blocks.py` ([scripts](../../scripts/ace/README.md)) on memory dumps (13 walked places, all 256 spots): no spot has 66h or 67h at +1.
  Jump opcode at +20h in 29 spots, at +10h in 23, never with the id.
- Spot 235 ($7000-$707F): byte 1 = $7001, jump = $7020-$7023 (id 66h) or $7010-$7013 (id 67h).
  All three vary in play: $7001 = 20h/1Ch in rooms 043/04B; room 0E0 has 02 38 03 38 and 77 34 47 38 (look like positions, unproven).
  $701C-$7023 are the four script timers, so $7020-$7023 is frame-choosable if something starts timers 3 and 4.
- Other ids: stack is 7E:1FF1-1FFA, out of write-back reach. ROM vectors: only NMI (0008) and IRQ (000C) are in RAM.
  Byte scan banks C0-C3 for JMP (a) / JML [a] with a < 0C00: the repeated matches read were false; single matches NOT read.

## Not searched
Debug room 3090, places outside the 13 dumps, battle blocks changing mid-fight, what writes $7000-$7023.

## Next check
List every script write to $7000, $7010-$7013, $7020-$7023 (event script dump). Proved wrong if $7001 can never be 66h/67h.
Untested idea: swap a block with 66h at +1 (Chained Kong, spot 5) onto object memory whose +20h is rewritten by walking.
