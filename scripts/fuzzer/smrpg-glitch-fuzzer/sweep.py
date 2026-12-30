"""sweep.py ROM SEED SECONDS [--states a,b,..] [--ep FRAMES] [--all] : menu fuzz from automatically built menu states.
For every after-fight state (--all adds the 55 plain saves) it opens every ordered pair of menu pages (page 1 opened and closed,
page 2 left open, or page 2 alone), every character row, and the list entry one step up, one step down or where the cursor starts.
From each it plays one short episode: half the time random buttons, half the time one button repeated at a random speed.
Screens that look the same to the menu cursors are played once. No knowledge of any glitch is used to choose a page, a row or a save. Hits carry the full input list."""
import sys, json, time, random, argparse, glob
from lab import *; from bot import *; from checks import *
A = argparse.ArgumentParser(); [A.add_argument(x) for x in ('rom', 'seed', 'seconds')]; A.add_argument('--states'); A.add_argument('--ep', type=int, default=450); A.add_argument('--all', action='store_true'); A.add_argument('--stop', action='store_true'); a = A.parse_args()
e = emu(a.rom); w = Watch(e); r = random.Random(int(a.seed)); t0 = time.time(); eps = fr = hits = known = closed = 0; ends = {}; done = {}
bases = a.states.split(',') if a.states else ([str(n) for n in range(55)] if a.all else []) + sorted(glob.glob('%s/%s_*after.st' % (STATES, a.rom)))
def go(log, seq):
    for b, n in seq:
        log.append((b, n)); e.step(b, n)
    return log
tap = lambda b, n: [(b, 2), ('', n)]
move = lambda f, t: tap('D' if t > f else 'U', 18) * abs(t - f)
def out(): return time.time() - t0 > float(a.seconds)
while not out():
    r.shuffle(bases)
    for base in bases:
        if out(): break
        e.load(state(a.rom, int(base) if base.isdigit() else base)); m_top = (C.string_at(w.a, 0xB5), e.iram[0x32], w.bag(C.string_at(w.a, 0xB5))); top = go([], tap('X', 90)); s_top = e.save()
        if e.wram[0xB] != 0xC3: continue
        plan = [(p, q) for p in (None, 0, 1, 2, 3, 4, 5, 6) for q in range(7)]; r.shuffle(plan)
        for p, q in plan:
            if out(): break
            e.load(s_top); L = list(top)
            if p is not None: go(L, move(0, p) + tap('A', 80) + tap('B', 60))
            go(L, move(p or 0, q) + tap('A', 80))
            if e.wram[0xB] != 0xC3: continue
            sig = lambda: bytes(e.wram[0x911:0x919]) + bytes(e.wram[0x928:0x92F]); seen = set()
            for c in range(3):
                if c: go(L, tap('D', 18))
                s_row = e.save(); L1 = go(list(L), tap('A', 45)); s_in = e.save()
                for step in ('', 'U', 'D'):
                    if out(): break
                    e.load(s_in); M = go(list(L1), tap(step, 18)) if step else list(L1)
                    if sig() in seen or e.wram[0xB] != 0xC3: continue
                    seen.add(sig()); w.reset(); w.menu = m_top; sd = r.randrange(1 << 30); bot = MenuFuzz(sd); f0 = e.frame; h = []; eps += 1
                    rep = [(r.choice('AAAAAAXYLRUDB'), 2), ('', r.randint(6, 45))] if r.random() < .5 else None
                    while e.frame - f0 < a.ep and not h and w.mode != 'battle':
                        for k, n in rep or bot.next(e, w.mode):
                            if n <= 0: continue
                            ran = 0
                            for _ in range(n):
                                e.step(k); ran += 1; h = [x for x in w.step() if not x[0].startswith('soft')]
                                if h: break
                            M.append((k, ran))
                            if h or e.frame - f0 >= a.ep: break
                    for k, n in [('B', 2), ('', 25)] * 8:      # back out of the menu, so the item, gear and party counts are compared
                        if h or w.mode in ('battle', 'field') or w.f < 2: break
                        ran = 0
                        for _ in range(n):
                            e.step(k); ran += 1; h = [x for x in w.step() if not x[0].startswith('soft')]
                            if h: break
                        M.append((k, ran))
                    if not h and w.mode == 'menu':      # still open after 8 presses: try longer before calling it stuck
                        for k, n in [('B', 3), ('', 60), ('A', 3), ('', 60), ('B', 3), ('', 60), ('B', 3), ('', 60)] * 5:
                            if w.mode != 'menu': break
                            M.append((k, n))
                            for _ in range(n): e.step(k); w.step()
                        if w.mode == 'menu': h = [('menu-stuck', 'menu will not close', w.f)]
                    ends[w.mode] = ends.get(w.mode, 0) + 1; closed += w.mode == 'field'; fr += e.frame - f0
                    if 'soft-known-fp-wrap' in w.seen:
                        known += 1; json.dump(dict(rom=a.rom, state=base, bot='repeat' if rep else 'random', seed=sd, pages=(p, q, c, step), hits=w.hits, log=M), open('%s/known_%s_%s_s%s_%d.json' % (OUT, a.rom, os.path.basename(base).split('.')[0], a.seed, known), 'w'))
                        print('known FP wrap %ds ep %d base %s pages %s->%s row %d step %s' % (time.time() - t0, eps, os.path.basename(base), p, q, c, step or '-'), flush=True)
                    if h:
                        hits += 1; nm = '%s/sweep_%s_%s_s%s_%d.json' % (OUT, a.rom, os.path.basename(base).split('.')[0], a.seed, hits)
                        json.dump(dict(rom=a.rom, state=base, bot='repeat' if rep else 'random', seed=sd, pages=(p, q, c, step), hits=h, log=M), open(nm, 'w'))
                        print('HIT %ds ep %d base %s pages %s->%s row %d step %s %s' % (time.time() - t0, eps, os.path.basename(base), p, q, c, step or '-', 'repeat %s' % rep if rep else 'random'), h, nm, flush=True)
                e.load(s_row)
        print('base done', os.path.basename(base), '%ds' % (time.time() - t0), 'episodes', eps, 'frames', fr, 'known', known, flush=True)
        done[base] = done.get(base, 0) + 1
        if hits and a.stop: break
    if hits and a.stop: break
print('SWEEP', a.rom, 'seed', a.seed, 'sec', round(time.time() - t0), 'episodes', eps, 'frames', fr, 'bases', len(done), 'base passes', sum(done.values()), 'hits', hits, 'known wraps', known, 'menus closed', closed, 'episodes ended in', ends, flush=True)
