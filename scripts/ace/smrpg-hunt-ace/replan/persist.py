# does a changed entry of the room object table (7E:3000) survive a normal room change? (FORCED marker, buttons to walk)
import sys, io, contextlib
sys.path.insert(0, '.')
from loadlab import new
from lab import state
e = new('mk'); done = 0
for n in range(55):
    if done >= 4: break
    for d in ('U', 'D', 'L', 'R', 'UB', 'DB', 'LB', 'RB'):
        try: e.load(state('JP', n))
        except Exception: break
        if e.wram[0xB] != 0xC0: break
        r = e.room()
        for i, v in enumerate((0x5A, 0xA5)): e.wram[0x33FE + i] = v      # entry of room 1FF, unused
        for k in range(30):
            e.step(d, 10)
            if e.room() != r or e.wram[0xB] != 0xC0: break
        if e.room() != r:
            e.step('', 240)
            print('preset', n, 'room %03X -> %03X' % (r, e.room()), 'mode %02X' % e.wram[0xB], 'marker after', bytes(e.wram[0x33FE:0x3400]).hex()); done += 1
            break
