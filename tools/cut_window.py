#!/usr/bin/env python3
"""Which Reset moments give a loadable mix of two Super Mario RPG saves?

    python cut_window.py NEW.srm:SLOT OLD.srm:SLOT

NEW is the game being played, OLD is the file already in the slot. SLOT is 1 to 4.
The game copies a save front to back, so a Reset at cut c leaves NEW[0:c] + OLD[c:].
The mix loads when bytes 000-7FB plus the 16-bit value at 7FC add up to FFFF (hex).
Calculated only: it does not know whether you can reach the timing.
"""
import sys

SIZE = 0x800
BYTE_US = 369.5 / 144  # measured: 144 bytes of the copy take 0.3695 ms


def load(spec):
    path, slot = spec.rsplit(":", 1)
    n = int(slot) - 1
    if not 0 <= n <= 3:
        sys.exit("slot must be 1 to 4")
    with open(path, "rb") as f:
        data = f.read()[n * SIZE:(n + 1) * SIZE]
    if len(data) != SIZE:
        sys.exit("%s has no slot %s" % (path, slot))
    return data


def ok(s):
    return s[0] != 0xFF and (sum(s[:0x7FC]) + s[0x7FC] + 256 * s[0x7FD]) & 0xFFFF == 0xFFFF


def describe(s):
    return "level %d, %d coins, room %03X, party size %d, Swap %s" % (
        s[0], s[0xAF] + 256 * s[0xB0], (s[0x3C0] + 256 * s[0x3C1]) & 0x1FF,
        s[0x3C2], "on" if s[0x452] & 4 else "off")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    new, old = load(sys.argv[1]), load(sys.argv[2])
    for name, s in (("new", new), ("old", old)):
        print("%s: %s%s" % (name, describe(s), "" if ok(s) else "  (does NOT load by itself)"))
    good = [c for c in range(1, SIZE - 4) if ok(new[:c] + old[c:])]
    runs = []
    for c in good:
        if runs and c == runs[-1][1] + 1:
            runs[-1][1] = c
        else:
            runs.append([c, c])
    kept = 0
    for a, b in runs:
        mix = new[:a] + old[a:]
        if mix == new or mix == old:
            continue  # the cut changes nothing
        kept += 1
        print("cuts %03X-%03X: %d stopping points, %.3f ms -> %s"
              % (a, b, b - a + 1, (b - a + 1) * BYTE_US / 1000, describe(mix)))
    if not kept:
        print("no cut gives a new file that loads")


if __name__ == "__main__":
    main()
