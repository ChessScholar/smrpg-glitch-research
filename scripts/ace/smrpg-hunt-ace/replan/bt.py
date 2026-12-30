# Spot 235 is only given a copy of script memory at battle start (C0:094F). Does that copy survive until the field menu?
import sys, io, contextlib, random
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    from t3 import *
e = emu('JP'); B = 0x17000; random.seed(1)
seg = lambda: bytes(e.wram[B:B+0x80]); live = lambda: bytes(e.bwram[0x3000:0x3080])
def same(a, b): return sum(x == y for x, y in zip(a, b))
done = 0
for n in list(range(16, 55)) + list(range(0, 15)):
    if done >= 3: break
    try: e.load(state('JP', n))
    except Exception: continue
    if e.wram[0xB] != 0xC0: continue
    r = e.room(); snap = None
    for k in range(120):
        e.step(random.choice(['U', 'D', 'L', 'R', 'UB', 'DB', 'LB', 'RB']), random.choice((12, 25, 40)))
        if same(seg(), live()) >= 120: snap = seg(); break
        if e.room() != r: break
    if snap is None: continue
    for k in range(900):
        e.step('A', 2); e.step('', 30)
        if k > 20 and e.wram[0xB] == 0xC0 and controllable(e): break
    e.step('', 120); ctl = controllable(e)
    print('preset', n, 'room %03X: battle copy seen; after battle (room %03X, control %s) same bytes %d/128, now %s' % (r, e.room(), ctl, same(seg(), snap), seg()[:8].hex(' ')), flush=True)
    if ctl: done += 1
