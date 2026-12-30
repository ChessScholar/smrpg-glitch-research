"""mkbattle.py ROM first last step [seeds] [limit] : for every save, plays the normal bot until a fight starts, then saves one state for each party
member's first command ring in that fight (earlier members just attack). Buttons only; the .json beside each state has every input from the plain save."""
import sys, json, pickle
from lab import *; from bot import *; from checks import *
PARTY = {0xFB80: 0, 0xFB00: 1, 0xFA80: 2}
def turn(e): return e.wram[0x750] | e.wram[0x751] << 8
def ring_up(e):      # is a command ring listening? Try Y on a throwaway copy: the special list sets $072A to 3
    if turn(e) not in PARTY: return False
    s = e.save(); e.step('', 8); e.step('Y', 2); e.step('', 40); ok = e.wram[0x72A] == 3; e.load(s); return ok
def goes_on(e, w, play, r, limit=2400):
    """Presses attack, special, cancel and nothing until the turn, FP, any HP or the mode changes. Returns a hit list: a rule that fired on the way, 'battle-stuck' after limit frames, or []."""
    look = lambda: (turn(e), e.wram[0xFA0C], w.mode) + tuple(e.wram[0xFA80 + 0x80 * k + o] for k in range(14) for o in (0x11, 0x12))
    x = look(); f = e.frame
    while w.mode == 'battle' and look() == x:
        if e.frame - f >= limit: return [('battle-stuck', 'nothing changed for %d frames' % limit, w.f)]
        b = r.choice(('A', 'A', 'B', 'Y', '')); h = play([(b, 2), ('', 28)] if b else [('', 60)])
        if h: return h
    return []
if __name__ == '__main__':
    tag, a, b, st = sys.argv[1], *map(int, sys.argv[2:5]); seeds = int(sys.argv[5]) if len(sys.argv) > 5 else 3; LIMIT = int(sys.argv[6]) if len(sys.argv) > 6 else 9000; e = emu(tag)
    for n in range(a, b, st):
        got = []
        for seed in range(1, seeds + 1):
            e.load(state(tag, n)); w = Watch(e); bot = NormalBot(seed); log = []; f0 = e.frame
            def go(seq):
                for k, c in seq:
                    log.append((k, c))
                    for _ in range(c): e.step(k); w.step()
            while e.frame - f0 < LIMIT and w.mode != 'battle':
                for k, c in bot.next(e, w.mode):
                    go([(k, c)])
                    if w.mode == 'battle': break
            if w.mode != 'battle': continue
            seen = set()
            for _ in range(60):
                if e.in_battle() and turn(e) not in seen and ring_up(e):
                    t = turn(e); seen.add(t); spot = PARTY[t] - 3 + min(3, e.iram[0x32]); who = e.iram[0x33 + spot]
                    f = '%s/%s_%03db%d_%d' % (STATES, tag, n, seed, spot); pickle.dump(e.save(), open(f + '.st', 'wb')); json.dump(dict(rom=tag, start=n, seed=seed, spot=spot, who=who, log=list(log)), open(f + '.json', 'w')); got.append((seed, spot, NAMES[who] if who < 5 else who))
                    if len(seen) >= min(3, e.iram[0x32]): break
                    go([('A', 3), ('', 30), ('A', 3), ('', 60)])
                else: go([('', 20)])
                if w.quiet > 200: break
            if got: break
        print(n, got or 'none', flush=True)
