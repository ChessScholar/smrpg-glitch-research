"""selftest.py ROM : forces one fault at a time by memory edit and shows which rule fires. Every hard rule must fire, and 'nothing forced' must stay quiet."""
import sys, json, random
from lab import *; from checks import *; from bot import *; import run as R
tag = sys.argv[1]; e = emu(tag); J = json.load(open('../out/recipe_%s_052.json' % tag))['log']; bad = 0
e.load(state(tag, 52)); w = Watch(e); st = {}
for i, (b, c) in enumerate(J):
    if i == len(J) - 39: st['field'] = e.save()
    e.step(b, c)
    if i == len(J) - 13: st['menu'] = e.save()
def sb(o, v): e.wram[S + o] = v & 255
def rd(o): return e.wram[S + o]
def quiet(n, f=None):
    for _ in range(n):
        if f: f()
        e.step(''); w.step()
def out():
    for _ in range(6):
        for b, c in (('B', 2), ('', 30)):
            for _ in range(c): e.step(b); w.step()
free = lambda lo, hi: next(i for i in range(lo, hi) if rd(i) == 0xFF)
def t(where, name, want, f):
    global bad
    e.load(st['field']); w.reset()
    if where == 'menu': m = w.menu or (w.prev, e.iram[0x32], w.bag(w.prev)); e.load(st['menu']); w.reset(); w.menu = m
    f(); quiet(40); got = [h[0] for h in w.hits if not h[0].startswith('soft')]; ok = (want in got) if want else not got; bad += not ok
    print(tag, 'ok  ' if ok else 'MISS', where, name, got, flush=True)
def iset(a, v): e.iram[a] = v
for wh in ('field', 'menu'): t(wh, 'nothing forced', None, lambda: (out() if wh == 'menu' else quiet(400)))
t('field', 'FP 249', 'fp-range', lambda: sb(0xB1, 249)); t('field', 'max FP 120', 'fp-range', lambda: sb(0xB2, 120)); t('field', 'coins 1255', 'coin-range', lambda: sb(0xB0, 4)); t('field', 'frog coins 1024', 'frog-range', lambda: sb(0xB4, 4))
t('field', 'Mario HP 255 of 120', 'hp-range0', lambda: sb(1, 255)); t('field', 'Peach level 31', 'level-range1', lambda: sb(20, 31)); t('field', 'Geno EXP 65535', 'level-range3', lambda: (sb(70, 255), sb(71, 255))); t('field', 'Mallow unknown move', 'move-range4', lambda: sb(99, 0x80))
t('field', 'item in gear list', 'gear-id', lambda: sb(free(0x64, 0x82), 0x70)); t('field', 'gear in item list', 'item-id', lambda: sb(free(0x82, 0x9F), 0x10)); t('field', 'write past the bag', 'overflow', lambda: sb(0xD4, 0x60))
t('field', 'party size 7', 'party', lambda: quiet(200, lambda: iset(0x32, 7))); t('field', 'Mario twice', 'party', lambda: quiet(200, lambda: iset(0x34, 0))); t('field', 'room 250', 'room-id', lambda: quiet(80, lambda: (iset(0x30, 0x50), iset(0x31, 2)))); t('field', 'Mario at x 1500', 'position', lambda: quiet(320, lambda: e.setpos(1500, 500, 0)))
t('field', 'used save block, 1 byte', 'saveblock0', lambda: (e.bwram.__setitem__(0x10, e.bwram[0x10] ^ 1), quiet(400))); t('field', 'empty save block, 1 byte', 'saveblock2', lambda: (e.bwram.__setitem__(0x1010, 0), quiet(400)))
t('menu', 'extra item', 'menu-item-gain', lambda: (sb(free(0x82, 0x9F), 0x60), out())); t('menu', 'extra gear', 'menu-gear-gain', lambda: (sb(free(0x64, 0x82), 0x10), out())); t('menu', 'coins +1', 'menu-coins', lambda: sb(0xAF, rd(0xAF) + 1)); t('menu', 'frog coins +1', 'menu-coins', lambda: sb(0xB3, rd(0xB3) + 1))
t('menu', 'Mario attack +1', 'menu-stats', lambda: sb(6, rd(6) + 1)); t('menu', 'Peach EXP +1', 'menu-stats', lambda: sb(30, rd(30) + 1)); t('menu', 'party size 4', 'menu-party', lambda: (iset(0x32, 4), out()))
st['battle'] = state(tag, '../states/%s_051b1_2.st' % tag)      # Peach's first turn in a fight reached with buttons
def tap(*seq):
    for b, c in seq:
        for bb, n in ((b, 2), ('', c)):
            for _ in range(n): e.step(bb); w.step()
def bt(name, want, f): st['field'], keep = st['battle'], st['field']; t('field', 'battle: ' + name, want, f); st['field'] = keep
wait = lambda: quiet(60)
bt('nothing forced', None, lambda: quiet(300)); bt('Therapy, page 1', None, lambda: (wait(), tap(('Y', 40), ('Y', 30), ('Y', 200))))
bt('FP charge off by one', 'battle-fp-cost', lambda: (wait(), tap(('Y', 40), ('Y', 30)), e.wram.__setitem__(0xFA0C, 36), quiet(1), e.wram.__setitem__(0xFA0C, 33), quiet(1)))
bt('FP 200', 'battle-fp-range', lambda: (wait(), e.wram.__setitem__(0xFA0C, 200), quiet(60))); bt('member HP above max', 'battle-hp0', lambda: (wait(), e.wram.__setitem__(0xFA92, 9), quiet(60)))
bt('two items at once', 'battle-bag', lambda: (wait(), sb(free(0x82, 0x9F), 0x60), sb(free(0x82, 0x9F), 0x61))); bt('weapon changed', 'battle-gear', lambda: (wait(), sb(12, 0x10)))
page2 = (('Y', 40), ('R', 30), ('Y', 30))
bt('page 2 special, known label on', None, lambda: (wait(), tap(*page2, ('Y', 200)))); lab = 'soft-known-page2-cost' in w.seen; bad += not lab; print(tag, 'ok  ' if lab else 'MISS', 'battle: that run carries the known label')
w.known = False; bt('page 2 special, known label off', 'battle-fp-cost', lambda: (wait(), tap(*page2, ('Y', 200)))); w.known = True
bt('page 2, FP charge off by one', 'battle-fp-cost', lambda: (wait(), tap(*page2), e.wram.__setitem__(0xFA0C, 36), quiet(1), e.wram.__setitem__(0xFA0C, 33), quiet(1)))
keep = st['battle']; st['battle'] = state(tag, '../states/%s_006b3_1.st' % tag)      # a party of two
bt('party of two, nothing forced', None, lambda: quiet(300))
bt('party of two, first member HP above max', 'battle-hp1', lambda: (wait(), e.wram.__setitem__(0xFB12, 9), quiet(60)))
bt('party of two, second member HP above max', 'battle-hp0', lambda: (wait(), e.wram.__setitem__(0xFA92, 9), quiet(60))); st['battle'] = keep
class Still:
    def next(s, e, mode): return [('', 60)]
def lock():
    real = e.step; e.step = lambda k='', n=1: real('', n)      # the game stops hearing the pad
    try: R.play(e, w, NormalBot(5), 4000, random.Random(1))
    finally: del e.step
from mkbattle import goes_on
def fight(dead):
    real = e.step; wait()
    if dead: e.step = lambda k='', n=1: real('', n)
    try:
        for h in goes_on(e, w, tap_list, random.Random(3)): w.hit(*h[:2])
    finally:
        if dead: del e.step
def tap_list(q):
    for b, n in q:
        for _ in range(n): e.step(b); w.step()
    return []
bt('pad ignored in a fight', 'battle-stuck', lambda: fight(True)); bt('pad works in a fight', None, lambda: fight(False))
st['field'] = state(tag, 52)      # a quiet spot: at the other one an enemy walks into Mario
t('field', 'pad ignored', 'stuck', lock); t('field', 'standing still for 4000 frames', None, lambda: R.play(e, w, Still(), 4000, random.Random(1)))
print(tag, 'MISSED', bad)
