"""mkhurt.py ROM SAVE SEED : reach a 'someone is hurt, back in the field' state by buttons only (normal bot). Saves state + full input log."""
import sys, json, pickle
from lab import *; from bot import *; from checks import *
tag, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); e = emu(tag); e.load(state(tag, n)); w = Watch(e); b = NormalBot(seed); log = []; calm = 0
for _ in range(4000):
    for k, c in b.next(e, w.mode):
        log.append((k, c))
        for _ in range(c): e.step(k); w.step()
    act = [e.iram[0x33 + i] for i in range(3)]; H = [(w.prev[k*20+1] | w.prev[k*20+2] << 8, w.prev[k*20+3] | w.prev[k*20+4] << 8) for k in act]
    calm = calm + 1 if w.mode == 'field' and w.quiet > 200 and controllable(e) else 0
    if calm >= 2 and any(0 < h < m for h, m in H) and (1 in act or n < 46):
        e.step('', 30); log.append(('', 30)); f = '%s/%s_%03dh%d' % (STATES, tag, n, seed); pickle.dump(e.save(), open(f + '.st', 'wb')); json.dump(dict(rom=tag, start=n, log=log, hits=w.hits), open(f + '.json', 'w'))
        print('ok', f, sum(c for _, c in log), 'frames', act, H, info(e)[1], w.hits); break
else: print('no', info(e))
