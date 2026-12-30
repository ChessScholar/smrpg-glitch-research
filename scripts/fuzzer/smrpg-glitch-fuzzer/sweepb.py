"""sweepb.py ROM SEED SECONDS [--states a,b,..] [--ep FRAMES] : battle menu fuzz from automatically built menu states.
Bases are the fight states of mkbattle.py (each party member's first command ring). For each it opens every ordered pair of battle menus
(A attack, Y special, X item, B defend/run; the first is opened and closed again, or left out), moves once in every direction or not at all,
then plays one short episode: half the time random buttons, half the time one button repeated at a random speed. All buttons are equally likely.
Afterwards it checks that the fight still goes on. Hits carry the full input list from the base state."""
import sys, json, time, random, argparse, glob
from lab import *; from bot import *; from checks import *; from mkbattle import ring_up, goes_on
A = argparse.ArgumentParser(); [A.add_argument(x) for x in ('rom', 'seed', 'seconds')]; A.add_argument('--states'); A.add_argument('--strict', action='store_true'); A.add_argument('--ep', type=int, default=600); a = A.parse_args()
e = emu(a.rom); w = Watch(e); w.known = not a.strict; r = random.Random(int(a.seed)); t0 = time.time(); eps = fr = hits = 0; soft = {}; rules = {}; done = {}; ends = {}
bases = a.states.split(',') if a.states else sorted(glob.glob('%s/%s_*b[0-9]_[0-2].st' % (STATES, a.rom)))
tap = lambda b, n: [(b, 2), ('', n)]
out = lambda: time.time() - t0 > float(a.seconds)
def play(seq, M):
    for k, n in seq:
        if n <= 0: continue
        ran = 0; h = []
        for _ in range(n):
            e.step(k); ran += 1; h = [x for x in w.step() if not x[0].startswith('soft')]
            if h: break
        M.append((k, ran))
        if h: return h
    return []
while not out():
    r.shuffle(bases)
    for base in bases:
        if out(): break
        e.load(state(a.rom, base)); w.reset(); play([('', 10)], []); s0 = e.save(); close = {}
        for p in 'AYXB':      # which button brings the command ring back?
            for c in 'BAXY':
                e.load(s0); e.step(p, 2); e.step('', 40); e.step(c, 2); e.step('', 40)
                if ring_up(e): close[p] = c; break
        plan = [(p, q, d) for p in ('', 'A', 'Y', 'X', 'B') for q in 'AYXB' for d in ('', 'U', 'D', 'L', 'R')]; r.shuffle(plan)
        for p, q, d in plan:
            if out(): break
            e.load(s0); w.reset(); w.mode = 'battle'; w.quiet = 0; M = [('', 10)]; eps += 1; f0 = e.frame; sd = r.randrange(1 << 30); bot = BattleFuzz(sd)
            rep = tap(r.choice('ABXYUDLRlr'), r.randint(6, 45)) if r.random() < .5 else None
            h = play((tap(p, 40) + (tap(close[p], 40) if p in close else []) if p else []) + tap(q, 40) + (tap(d, 25) if d else []), M)
            f1 = e.frame
            while not h and e.frame - f1 < a.ep: h = play(rep or bot.next(e, w.mode), M)
            if not h and w.mode == 'battle':      # does the fight still go on?
                h = goes_on(e, w, lambda q: play(q, M), r)
            fr += e.frame - f0; ends[w.mode] = ends.get(w.mode, 0) + 1
            for z in w.seen:
                if z.startswith('soft'): soft[z] = soft.get(z, 0) + 1
            if h:
                hits += 1; k = h[0][0]; rules[k] = rules.get(k, 0) + 1
                if rules[k] <= 25:
                    nm = '%s/sweepb_%s_%s_s%s_%d.json' % (OUT, a.rom, os.path.basename(base).split('.')[0], a.seed, hits)
                    json.dump(dict(rom=a.rom, state=base, bot='repeat' if rep else 'random', seed=sd, pages=(p, q, d), hits=h, log=M), open(nm, 'w'))
                    print('HIT %ds ep %d base %s menus %s->%s dir %s %s' % (time.time() - t0, eps, os.path.basename(base), p or '-', q, d or '-', 'repeat %s' % rep if rep else 'random'), h, os.path.basename(nm), flush=True)
        done[base] = done.get(base, 0) + 1; print('base done', os.path.basename(base), 'close', close, '%ds' % (time.time() - t0), 'episodes', eps, 'frames', fr, 'hits', rules, flush=True)
print('SWEEPB', a.rom, 'seed', a.seed, 'sec', round(time.time() - t0), 'episodes', eps, 'frames', fr, 'bases', len(done), 'base passes', sum(done.values()), 'hits', rules, 'soft', soft, 'ended in', ends, flush=True)
