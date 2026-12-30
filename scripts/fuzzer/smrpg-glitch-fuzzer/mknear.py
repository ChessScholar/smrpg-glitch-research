"""mknear.py ROM : button-only start states part-way along the FP wrap route. A = Equip opened and closed, B = also in Special with Peach picked."""
import sys, json, pickle
from lab import *
tag = sys.argv[1]; L = json.load(open('%s/%s_052h1.json' % (STATES, tag)))['log']; e = emu(tag); e.load(state(tag, 52))
A = [('X', 90)] + [('D', 20)] * 3 + [('A', 90), ('B', 90)]; B = [('U', 20), ('A', 90), ('D', 20), ('D', 20), ('A', 60)]
for b, c in L: e.step(b, c)
for n, part in (('A', A), ('B', B)):
    for b, c in part: e.step(b, 2); e.step('', c); L += [(b, 2), ('', c)]
    f = '%s/%s_052near%s' % (STATES, tag, n); pickle.dump(e.save(), open(f + '.st', 'wb')); json.dump(dict(rom=tag, start=52, log=L), open(f + '.json', 'w')); print(tag, n, hex(e.wram[0x2A06]), bytes(e.wram[0x928:0x92F]).hex())
