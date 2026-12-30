"""run.py ROM BOT SEEDS FRAMES STATES [--cold FILE] [--make-cold FILE] [--tag NAME] [--keep-going]
Plays FRAMES frames per state and seed. Prints hits; writes out/<tag>_*.json with state, seed and the exact inputs."""
import sys, json, time, argparse, random, pickle
from lab import *; from bot import *; from checks import *
def play(e, w, bot, frames, rng, stop=True):
    log = []; f0 = e.frame; t = 0; quietpos = None; still = 0
    while e.frame - f0 < frames:
        for k, n in bot.next(e, w.mode):
            if n <= 0: continue
            log.append((k, n))
            for _ in range(n):
                e.step(k); h = w.step()
            if stop and any(not x[0].startswith('soft') for x in h): return log
        sig = (e.pos(), e.room(), e.wram[0xB], w.prev, w.mode)
        if sig == quietpos: still += e.frame - t
        else: still = 0; quietpos = sig
        t = e.frame
        if still > 1500:
            still = 0
            if w.mode != 'battle' and not responsive(e, rng): w.hit('stuck', 'no answer to any button, room %X pos %s menu %02X' % (e.room(), e.pos(), e.wram[0xB])); return log
    return log
if __name__ == '__main__':
    A = argparse.ArgumentParser(); [A.add_argument(x) for x in ('rom', 'bot', 'seeds', 'frames', 'states')]
    A.add_argument('--cold'); A.add_argument('--make-cold'); A.add_argument('--tag', default='run'); A.add_argument('--keep-going', action='store_true')
    a = A.parse_args(); s0, s1 = map(int, a.seeds.split('-')); e = emu(a.rom); cold = pickle.load(open(a.cold, 'rb')) if a.cold else None
    w = Watch(e, cold); tot = 0; nh = 0; acc = None; t0 = time.time(); cov = dict(rooms=set(), battles=0, menus=0, moves=0, runs=0, levelups=0, item_up=0, item_down=0, coin_change=0, fp_spent=0, gear_change=0, gameover=0, saves=0, battle_specials=0, battle_items=0, item_used_in_menu=0)
    for st in a.states.split(','):
        sv = state(a.rom, int(st) if st.isdigit() else st)
        for seed in range(s0, s1):
            e.load(sv); w.reset(); f0 = e.frame; b0 = w.regions(); lm = None; bot = BOTS[a.bot](seed); w.count = cov
            orig = w.step
            def step(o=orig):
                m0, p, g0 = w.mode, w.prev, w.bfp; h = o(); q = w.prev
                if w.mode == 'battle' == m0 and w.bf > 30: cov['battle_specials'] += (w.bfp or 0) < (g0 or 0); cov['battle_items'] += p != q and len(w.bag(q)) < len(w.bag(p))
                if p != q:
                    cov['levelups'] += any(q[k*20] > p[k*20] for k in range(5)); n = len(w.bag(q)) - len(w.bag(p))
                    cov['item_up'] += n > 0; cov['item_down'] += n < 0; cov['item_used_in_menu'] += n < 0 and w.mode == 'menu'
                    cov['coin_change'] += p[0xAF:0xB1] != q[0xAF:0xB1]; cov['fp_spent'] += q[0xB1] < p[0xB1]; cov['gear_change'] += any(p[k*20+12:k*20+15] != q[k*20+12:k*20+15] for k in range(5))
                if w.f % 120 == 0:
                    v = C.string_at(ptr(e.bwram), 0x2000); cov['saves'] += v != cov.get('_sv', v) and w.f > 120; cov['_sv'] = v
                if w.mode != m0:
                    if w.mode == 'battle': cov['battles'] += 1
                    if w.mode == 'menu': cov['menus'] += 1
                return h
            w.step = step; log = play(e, w, bot, int(a.frames), random.Random(seed), not a.keep_going); w.step = orig
            cov['rooms'].add(w.room); cov['rooms'].update(w.recent); cov['moves'] += len(w.recent) - 1; cov['runs'] += 1; tot += e.frame - f0
            if a.make_cold:
                n = w.regions(); d = [x ^ y for x, y in zip(n, b0)]; acc = d if acc is None else [x | y for x, y in zip(acc, d)]
            for h in w.hits:
                nh += not h[0].startswith('soft'); print(a.rom, st, 'seed', seed, 'HIT' if not h[0].startswith('soft') else 'soft', *h, flush=True)
            if any(not h[0].startswith('soft') for h in w.hits):
                fn = '%s/%s_%s_%s_s%d.json' % (OUT, a.tag, a.rom, os.path.basename(str(st)).split('.')[0], seed)
                json.dump(dict(rom=a.rom, state=st, bot=a.bot, seed=seed, hits=w.hits, log=log), open(fn, 'w'))
    if a.make_cold:
        pickle.dump([int.from_bytes(bytes(0 if c else 255 for c in x.to_bytes(n, 'little')), 'little') for x, n in zip(acc, (len(e.wram), len(e.bwram), len(e.iram)))], open(a.make_cold, 'wb'))
    cov.pop('_sv', 0); cov.pop('gameover'); print('COV', json.dumps({k: (sorted(v) if isinstance(v, set) else v) for k, v in cov.items()}))
    print('DONE', a.rom, a.bot, 'frames', tot, 'runs', cov['runs'], 'rooms', len(cov['rooms']), 'battles', cov['battles'], 'menus', cov['menus'], 'hard hits', nh, 'sec', round(time.time() - t0), flush=True)
