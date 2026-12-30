"""mklate.py ROM PART PARTS [seeds=2] [limit=9000] : from the fight states of mkbattle.py, plays on with a player who likes specials and saves later turns:
'fp' = 7 FP or less, 'ko' = a member has fallen, 'ek' = an enemy has fallen, each at a member's command ring. Buttons only, full input log beside each state."""
import sys, json, pickle, glob, random
from lab import *; from bot import *; from checks import *; from mkbattle import turn, ring_up, PARTY
class Caster(NormalBot):
    def next(s, e, mode):
        r = s.r
        if mode != 'battle' or r.random() < .3: return super().next(e, mode)
        tap = lambda b, w: [(b, 3), ('', w)]
        return tap('Y', 40) + (tap(r.choice('DDU'), 15) if r.random() < .6 else []) + tap('Y', 35) + tap('Y', r.randint(60, 160))
tag, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); seeds = int(sys.argv[4]) if len(sys.argv) > 4 else 2; LIMIT = int(sys.argv[5]) if len(sys.argv) > 5 else 9000
e = emu(tag); w = Watch(e); hp = lambda k: e.wram[0xFA80 + 0x80 * k + 0x11] | e.wram[0xFA80 + 0x80 * k + 0x12] << 8
first = {}
for f in sorted(glob.glob('%s/%s_*b[0-9]_[0-2].st' % (STATES, tag))): first.setdefault(os.path.basename(f)[:6], f)      # one base per save
for n, (sv, f) in enumerate(sorted(first.items())):
    if n % parts != part: continue
    b = json.load(open(f[:-3] + '.json')); got = {}; hits = []
    for seed in range(70, 70 + seeds):
        e.load(state(tag, f)); w.reset(); bot = Caster(seed); log = []; f0 = e.frame; last = 0
        while e.frame - f0 < LIMIT and len(got) < 3:
            for k, c in bot.next(e, w.mode):
                log.append((k, c))
                for _ in range(c): e.step(k); w.step()
            if w.mode != 'battle' or w.bf < 200 or turn(e) not in PARTY or turn(e) == last: continue
            size = min(3, e.iram[0x32]); en = [e.wram[0xFC00 + 0x80 * k + 0x13] | e.wram[0xFC00 + 0x80 * k + 0x14] << 8 for k in range(4)]
            c = dict(fp=e.wram[0xFA0C] <= 7, ko=any(hp(k) == 0 for k in range(size)), ek=any(0 < m < 9999 and hp(3 + k) == 0 for k, m in enumerate(en)))
            new = [x for x in c if c[x] and x not in got]
            if new and ring_up(e):
                last = turn(e)
                for x in new:
                    p = '%s/%s%s%d' % (STATES, sv, x, seed); pickle.dump(e.save(), open(p + '.st', 'wb')); got[x] = seed
                    json.dump(dict(rom=tag, start=b['start'], seed=seed, spot=PARTY[last] - 3 + size, who=e.iram[0x33 + PARTY[last] - 3 + size], fp=e.wram[0xFA0C], log=b['log'] + log), open(p + '.json', 'w'))
        hits += [h for h in w.hits]
    print(sv, got or 'none', 'rules', [h[:2] for h in hits], flush=True)
