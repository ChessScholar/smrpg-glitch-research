"""mkafter.py ROM first last step : for every save, plays the normal bot until a fight is over and someone is hurt, then saves a state + input log.
Same rule for every save. Saves with no fight within the frame limit are skipped and listed."""
import sys, json, pickle
from lab import *; from bot import *; from checks import *
tag, a, b, s = sys.argv[1], *map(int, sys.argv[2:5]); e = emu(tag); LIMIT = 9000
for n in range(a, b, s):
    f = '%s/%s_%03dafter' % (STATES, tag, n); done = False
    for seed in (1, 2):
        e.load(state(tag, n)); w = Watch(e); bot = NormalBot(seed); log = []; f0 = e.frame
        while e.frame - f0 < LIMIT and not done:
            for k, c in bot.next(e, w.mode):
                log.append((k, c))
                for _ in range(c): e.step(k); w.step()
            act = [e.iram[0x33 + i] for i in range(min(3, e.iram[0x32]))] if e.iram[0x32] <= 5 else []
            H = [(w.prev[k*20+1] | w.prev[k*20+2] << 8, w.prev[k*20+3] | w.prev[k*20+4] << 8) for k in act if k < 5]
            if w.mode == 'field' and w.quiet > 200 and any(0 < h < m for h, m in H) and controllable(e):
                pickle.dump(e.save(), open(f + '.st', 'wb')); json.dump(dict(rom=tag, start=n, seed=seed, log=log), open(f + '.json', 'w')); done = True
                print(n, 'after-fight state', seed, sum(c for _, c in log), act, H, [x for x in w.hits], flush=True)
        if done: break
    if not done: print(n, 'none', flush=True)
