"""explore.py ROM STATE SEED SECONDS [menu|wild] [--tag T] : novelty-guided fuzz. Keeps a save state for every new situation
(menu cursors + FP, or room + position), restarts from the least-tried ones, checks every frame. Writes the full input list of a hit."""
import sys, json, time, random, zlib, argparse
from lab import *; from bot import *; from checks import *
def group(w): b = w.prev; return (b[0xB1], b[0xAF:0xB1], b[0xB3:0xB5], sum(x != 0xFF for x in b[0x64:0xAF]))   # FP, coins, frog coins, bag size
def area(e, w): return (group(w), bytes(e.wram[0x911:0x919]) + bytes((e.wram[0x928], e.wram[0x92C], e.wram[0x92D])) if w.mode == 'menu' else e.room())   # resources + which screen; every area gets equal attention
def cell(e, w):
    if w.mode == 'battle': return ('b',)
    if w.mode == 'menu': return ('m', bytes(e.wram[0x911:0x919]) + bytes(e.wram[0x928:0x92F]) + bytes(e.wram[0x931:0x937]), group(w))   # $092F is a frame counter
    x, y, z = e.pos(); return ('f', e.room(), x // 24, y // 24, z // 12)
class Leftovers:
    """Spots memory a screen did not clean up: the same screen and cursor, but a low-WRAM byte holding a value never seen there.
    Bytes with more than 6 different values overall are counters or timers and are ignored."""
    def __init__(s): s.vals = {}; s.ref = {}; s.seen = set()
    def new(s, e, key):
        b = C.string_at(ptr(e.wram), 0x3000); a = s.ref.get(key)
        if a is None: s.ref[key] = b; return None
        x = int.from_bytes(a, 'little') ^ int.from_bytes(b, 'little'); out = None; x = x.to_bytes(0x3000, 'little'); i = -1
        for i in [i for i, c in enumerate(x) if c]:
            v = s.vals.setdefault(i, {a[i]})
            if len(v) <= 6:
                v.add(b[i])
                if len(v) <= 6 and (key, i, b[i]) not in s.seen: s.seen.add((key, i, b[i])); out = (i, b[i])
        return out
if __name__ == '__main__':
    A = argparse.ArgumentParser(); [A.add_argument(x) for x in ('rom', 'state', 'seed', 'seconds')]; A.add_argument('bot', nargs='?', default='menu'); A.add_argument('--tag', default='exp'); A.add_argument('--epoch', type=float, default=280); A.add_argument('--dbg', action='store_true'); a = A.parse_args()
    st0 = int(a.state) if a.state.isdigit() else a.state; e = emu(a.rom); e.load(state(a.rom, st0)); w = Watch(e); r = random.Random(int(a.seed)); bot = BOTS[a.bot](int(a.seed))
    pack = lambda: (zlib.compress(e.save()[0], 1), [x for x in (w.prev, w.menu, w.mode, w.quiet, w.room, w.rn, w.rc)])
    t0 = time.time(); fr = 0; tries = 0; found = None; md = {}; dbg = {}; root = pack(); ep = 0; tend = 0; lo = Leftovers()
    while time.time() - t0 < float(a.seconds) and not found:
        if time.time() > tend:   # new epoch: different leftovers in memory. Random warm-up play first, then a fresh archive
            tend = time.time() + a.epoch; ep += 1; wl = []; lo.seen = set(); lo.ref = {}
            e.load((zlib.decompress(root[0]), 0)); w.reset(); w.prev, w.menu, w.mode, w.quiet, w.room, w.rn, w.rc = root[1]
            for _ in range(r.choice((0, 15, 40)) if ep > 1 else 0):
                for b, n in bot.next(e, w.mode):
                    if n <= 0: continue
                    wl.append((b, n))
                    for _ in range(n): e.step(b); h = w.step(); fr += 1
                if any(not x[0].startswith('soft') for x in h): found = (h, wl); break
                if w.mode == 'battle': break
            if found: break
            if w.mode == 'battle' and a.bot == 'menu': tend = 0; continue
            arc = {cell(e, w): [pack(), wl, 0]}; grp = {area(e, w): list(arc)}
        g = r.choice(list(grp)); ks = r.sample(grp[g], min(12, len(grp[g]))); k = min(ks, key=lambda c: arc[c][2]); c = arc[k]; c[2] += 1; tries += 1
        e.load((zlib.decompress(c[0][0]), 0)); w.reset(); w.prev, w.menu, w.mode, w.quiet, w.room, w.rn, w.rc = c[0][1]; bot.res = None; log = []; base = c[1]
        left = r.randint(2, 4); again = None
        while left > 0:
            left -= 1; g0 = group(w); acts = again or bot.next(e, w.mode)
            for b, n in acts:
                if n <= 0: continue
                log.append((b, n))
                for _ in range(n): e.step(b); h = w.step(); fr += 1; md[w.mode] = md.get(w.mode, 0) + 1
                if any(not x[0].startswith('soft') for x in h): found = (h, base + log); break
            if found or (a.bot == 'menu' and w.mode == 'battle'): break
            if again is None and group(w) != g0 and w.mode == 'menu' and r.random() < .5:   # a press changed a resource: do it again, many times
                k1 = [x for x in log[-len(acts):] if x[0]][-1:]; again = [(k1[0][0], k1[0][1]), ('', r.randint(8, 40))] if k1 else None; left += r.randint(5, 40) if again else 0
            q = cell(e, w)
            if w.mode == 'menu' and e.wram[0x92A] == 6 and e.wram[0x928] == 2 and e.wram[0x929] == 2: dbg[(bytes(e.wram[0x928:0x92F]).hex(), e.wram[0x2A06])] = dbg.get((bytes(e.wram[0x928:0x92F]).hex(), e.wram[0x2A06]), 0) + 1
            if q[0] != 'b' and q not in arc and len(arc) < 5000: left += 2; arc[q] = [pack(), base + log, 0]; grp.setdefault(area(e, w), []).append(q)
            nv = lo.new(e, bytes(e.wram[0x928:0x92F])) if w.mode == 'menu' and e.wram[0xB] == 0xC3 else None
            if nv and len(arc) < 5000: q2 = q + nv; left += 2; arc[q2] = [pack(), base + log, 0]; grp.setdefault((area(e, w), 'left'), []).append(q2)
            elif q in arc and r.random() < .2: arc[q][0], arc[q][1] = pack(), base + log   # keep varied histories: same screen, different leftovers
    print('EXPLORE', a.rom, a.state, 'seed', a.seed, 'frames', fr, 'tries', tries, 'epochs', ep, 'cells', len(arc), 'groups', len(grp), 'fp', sorted({(g[0][0] if g[1] != 'left' else g[0][0][0]) for g in grp}), 'modes', md, 'sec', round(time.time() - t0), 'HIT %s' % found[0] if found else 'no hit', flush=True)
    if found:
        fn = '%s/%s_%s_%s_s%s.json' % (OUT, a.tag, a.rom, os.path.basename(a.state).split('.')[0], a.seed)
        json.dump(dict(rom=a.rom, state=a.state, bot=a.bot, seed=a.seed, hits=found[0], log=found[1]), open(fn, 'w')); print('wrote', fn)
    if '--dbg' in sys.argv: print(dbg)
