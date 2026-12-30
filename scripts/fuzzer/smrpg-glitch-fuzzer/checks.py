"""checks.py : the oracle. Watch.step() is called after EVERY emulated frame; hits are (rule, detail).
HARD rules are meant to be impossible in normal play. SOFT rules (names starting 'soft-') are hints only and never count as finds."""
import ctypes as C, json, os
from lab import *
def ptr(a, o=0): return C.addressof(a) + o
COST = 0x3A20F3      # FP cost of special 0, 12 bytes apart, same in both ROMs
ITEM0, FF = 0x60, b'\xff' * 0x2F0
class Watch:
    known = True      # False: count the known page 2 charge as a hard hit (used to test the battle search)
    def __init__(s, e, cold=None):
        s.e = e; s.a = ptr(e.wram, S); s.hits = []; s.seen = set(); s.cold = cold
        s.cost = [e._rom[COST + 12 * i] for i in range(27)]; s.moves = json.load(open(os.path.join(BASE, 'rooms.json'))); s.any = set(s.moves['anywhere']); s.reset()
    def reset(s):
        e = s.e; s.fpok = None; s.prev = C.string_at(s.a, 0xB5); s.bad = {}; s.quiet = 99; s.menu = None; s.room = e.room(); s.rc = 0; s.rn = s.room
        s.f = 0; s.mode = 'menu' if e.wram[0xB] == 0xC3 else 'field'; s.bf = 0; s.bfp = None; s.raw = []; s.slots = s.slotsum(); s.slotbad = 0; s.recent = [s.room]; s.base = s.regions() if s.cold else None; s.menu = (s.prev, e.iram[0x32], s.bag(s.prev)) if s.mode == 'menu' else None; s.seen = set(); s.hits = []
    def hit(s, rule, d):
        if rule not in s.seen: s.seen.add(rule); s.hits.append((rule, d, s.f))
    def persist(s, rule, cond, d, n):
        if cond:
            c = s.bad[rule] = s.bad.get(rule, 0) + 1
            if c == n: s.hit(rule, d() if callable(d) else d)
        elif rule in s.bad: s.bad[rule] = 0
    def regions(s): return [int.from_bytes(C.string_at(ptr(a), len(a)), 'little') for a in (s.e.wram, s.e.bwram, s.e.iram)]
    def slotsum(s):
        out = []
        for n in range(4):
            b = C.string_at(ptr(s.e.bwram, n * 0x800), 0x7FE)
            if len(s.raw) < 4: s.raw.append(b)
            out.append((b[0] == 0xFF and b == s.raw[n]) or (b[0x7FC] | b[0x7FD] << 8) == (sum(b[:0x7FC]) & 0xFFFF) ^ 0xFFFF)
        return out
    def step(s):
        e = s.e; s.f += 1
        s.quiet = 0 if e.iram[0x42] == 1 and e.iram[0x60] == 1 else s.quiet + 1
        mb = e.wram[0xB]
        mode = 'battle' if s.quiet < 8 else 'menu' if mb == 0xC3 else 'field' if mb == 0xC0 else 'other'
        b = C.string_at(s.a, 0xB5); p = s.prev
        # --- pause menu: snapshot on entry, compare while open
        if mode == 'menu' and s.mode != 'menu': s.menu = (p, e.iram[0x32], s.bag(p))
        if mode != 'menu': 
            if s.menu and s.mode == 'menu' and mode == 'field': s.menu_exit(b)
            s.menu = None
        if b != p: s.known_wrap(p, b, mode); s.changed(p, b, mode)
        s.ranges(b, mode)
        if mode == 'battle': s.battle(p, b)
        else: s.bf = 0; s.bfp = None
        # --- rooms
        if mode in ('field', 'menu') and s.quiet > 30:
            r = e.room()
            if r != s.rn: s.rn = r; s.rc = 0
            s.rc += 1
            if s.rc == 20 and r != s.room: s.moved(s.room, r); s.room = r
            if s.rc > 60:
                n = e.iram[0x32]; ids = list(e.iram[0x33:0x33 + min(n, 5)])
                s.persist('party', not 1 <= n <= 5 or len(set(ids)) != len(ids) or max(ids + [0]) > 4, lambda: 'size %d ids %s' % (n, ids), 60)
                x, y, z = e.pos()
                s.persist('position', x > 1100 or y > 1100 or (z > 700 and z < 4000) or 4000 <= z < 4080, lambda: 'room %X pos %d,%d,%d' % (r, x, y, z), 180)
        s.mode, s.prev = mode, b
        if s.f % 30 == 0: s.persist('overflow', C.string_at(s.a + 0xD0, 0x2F0) != FF, s.spill, 1)   # unused bytes right after the bag, all FF in every save
        if s.f % 120 == 0:
            v = s.slotsum()
            for n in range(4): s.persist('saveblock%d' % n, s.slots[n] and not v[n], 'save block %d checksum broken' % n, 3)
            if s.cold: s.canary()
        return s.hits
    def saved(s): return [C.string_at(ptr(s.e.bwram, n * 0x800), 0xB5) for n in range(4)]
    def reloaded(s, b):   # Game Over + Continue: bag, coins and frog coins now all equal a save block, so gains against the old game are normal
        return any(v[0x64:0xB1] == b[0x64:0xB1] and v[0xB3:0xB5] == b[0xB3:0xB5] for v in s.saved())
    def spill(s):
        b = C.string_at(s.a + 0xD0, 0x2F0); i = [k for k, c in enumerate(b) if c != 0xFF]; return '$7F:%04X=%02X, %d unused bytes written past the bag' % (0xF8D0 + i[0], b[i[0]], len(i))
    @staticmethod
    def bag(b): return sorted(x for x in b[0x82:0xAF] if x != 0xFF)
    @staticmethod
    def gear(b): return sorted([x for x in b[0x64:0x82] if x != 0xFF] + [b[k * 20 + o] for k in range(5) for o in (12, 13, 14) if b[k * 20 + o] != 0xFF])
    def page1_cost(s, b, i):
        """The known page 2 charge: entry 7 and up of the acting member's list is charged what the entry 6 places earlier costs. None if it does not apply."""
        if not s.known: return None
        k, z = divmod((s.e.wram[0x750] | s.e.wram[0x751] << 8) - 0xFA80, 0x80); n = min(3, s.e.iram[0x32]); who = s.e.iram[0x33 + n - 1 - k] if z == 0 and 0 <= k < n else 9
        if who > 4: return None
        m = int.from_bytes(b[who*20+16:who*20+20], 'little'); l = [x for x in range(27) if m >> x & 1]
        return s.cost[l[l.index(i) - 6]] if i in l and l.index(i) >= 6 else None
    def battle(s, p, b):
        """Rules for fights. Battle FP is $7E:FA0C, the picked special's id $0539, $072A is 3 while a special list is open; party members at $7E:FA80 + $80 k, HP +$11, max +$13."""
        e = s.e; w = e.wram; f = w[0xFA0C]; g = s.bfp; s.bfp = f; s.bf += 1
        if s.bf < 30: return
        if g is not None and f != g and w[0x72A] == 3:
            c = s.cost[w[0x539]] if w[0x539] < 27 else None; d = (g - f) & 255
            if d != c and d < 128: s.hit('soft-known-page2-cost' if d == s.page1_cost(b, w[0x539]) else 'battle-fp-cost', 'FP %d -> %d for special %d, which costs %s (list row %d)' % (g, f, w[0x539], c, w[0x55C]))
        s.persist('battle-fp-range', f > b[0xB2], lambda: 'battle FP %d, max %d' % (f, b[0xB2]), 30)
        for k in range(3):
            if k >= e.iram[0x32]: break      # members fill the slots from the last one back, so slot k is member size-1-k; the rest is filler memory
            a = 0xFA80 + 0x80 * k; h, m = w[a + 0x11] | w[a + 0x12] << 8, w[a + 0x13] | w[a + 0x14] << 8
            s.persist('battle-hp%d' % k, h > m or m > 999, lambda: 'party spot %d HP %d/%d' % (min(3, e.iram[0x32]) - k, h, m), 30)
        if p != b:
            x, y = p[0x82:0xAF], b[0x82:0xAF]
            if x != y:
                lost, won = [sum(max(0, u.count(i) - v.count(i)) for i in set(u) if i != 0xFF) for u, v in ((x, y), (y, x))]
                if lost > 1 or won > 1: s.hit('battle-bag', 'items %s -> %s' % (x.hex(), y.hex()))
            for k in range(5):
                if p[k*20+12:k*20+15] != b[k*20+12:k*20+15]: s.hit('battle-gear', '%s %s -> %s' % (NAMES[k], p[k*20+12:k*20+15].hex(), b[k*20+12:k*20+15].hex()))
            if p[0x64:0x82] != b[0x64:0x82]: s.hit('battle-gear', 'gear list changed in a fight')
    def known_wrap(s, p, b, mode):
        """The FP wrap ChessScholar already knows: Special page, Peach, list entry 7 of 7, cost 8, FP below 8, and only FP and HP bytes change.
        Its FP value is excused until something other than spending 1 to 16 FP changes it. Any other way past max FP is still a hit."""
        e = s.e; f, g = p[0xB1], b[0xB1]
        if f == g and p[0xB2] == b[0xB2]: return
        row = e.wram[0x929]; hp = {k * 20 + o for k in range(5) for o in (1, 2)}
        if mode == 'menu' and f < 8 and g == (f - 8) & 255 and p[0xB2] == b[0xB2] and e.wram[0x928] == 2 and e.wram[0x92A] == 6 and e.wram[0x92D] == 7 and row < 3 and e.iram[0x33 + row] == 1 \
           and all(p[i] == b[i] or i == 0xB1 or i in hp for i in range(0xB5)): s.fpok = g; s.hit('soft-known-fp-wrap', 'FP %d -> %d, Peach entry 7' % (f, g))
        elif s.fpok is not None and f == s.fpok and 1 <= f - g <= 16 and p[0xB2] == b[0xB2]: s.fpok = g
        else: s.fpok = None
    def ranges(s, b, mode):
        if b == s.prev and not any(s.bad.values()): return
        P = s.persist
        P('fp-range', (b[0xB1] > b[0xB2] and b[0xB1] != s.fpok) or b[0xB2] > 99, lambda: 'FP %d / max %d (%s)' % (b[0xB1], b[0xB2], mode), 4)
        P('coin-range', (b[0xAF] | b[0xB0] << 8) > 999, lambda: 'coins %d' % (b[0xAF] | b[0xB0] << 8), 4)
        P('frog-range', (b[0xB3] | b[0xB4] << 8) > 999, lambda: 'frog coins %d' % (b[0xB3] | b[0xB4] << 8), 4)
        for k in range(5):
            c = b[k * 20:k * 20 + 20]; hp, mx, xp = c[1] | c[2] << 8, c[3] | c[4] << 8, c[10] | c[11] << 8
            P('hp-range%d' % k, hp > mx or mx > 999 or mx == 0, lambda: '%s HP %d/%d' % (NAMES[k], hp, mx), 4)
            P('level-range%d' % k, not 1 <= c[0] <= 30 or xp > 9999, lambda: '%s level %d exp %d' % (NAMES[k], c[0], xp), 4)
            P('move-range%d' % k, c[19] & 0xF8, lambda: '%s move bits %s' % (NAMES[k], c[16:20].hex()), 4)
        P('gear-id', any(x != 0xFF and x >= ITEM0 for x in b[0x64:0x82]), lambda: 'gear list ' + b[0x64:0x82].hex(), 30)
        P('item-id', any(x != 0xFF and not ITEM0 <= x < 0xB0 for x in b[0x82:0xAF]), lambda: 'item list ' + b[0x82:0xAF].hex(), 30)
    def changed(s, p, b, mode):
        if s.menu:
            q, n, bag = s.menu; same = lambda x, y: x[0] == y[0] and x[3:12] == y[3:12] and x[16:20] == y[16:20]
            for k in range(5):
                o = k * 20
                if not same(b[o:o+20], q[o:o+20]) and not any(same(b[o:o+20], v[o:o+20]) for v in s.saved()): s.persistless('menu-stats', '%s %s -> %s' % (NAMES[k], q[o:o+20].hex(), b[o:o+20].hex()))
            if (b[0xAF:0xB1] != q[0xAF:0xB1] or b[0xB3:0xB5] != q[0xB3:0xB5]) and not s.reloaded(b): s.hit('menu-coins', '%s -> %s' % (q[0xAF:0xB5].hex(), b[0xAF:0xB5].hex()))
            g = s.bag(b)
            if len(g) > len(bag): s.bad['mi'] = s.bad.get('mi', 0)
            if any(g.count(x) > bag.count(x) for x in set(g)): s.pend = g
        elif mode != 'menu' and s.quiet > 30:
            up = len(s.bag(b)) - len(s.bag(p))
            if up > 3 and p[0xB5-1:] == b[0xB5-1:]: s.hit('soft-items-jump', '+%d items in one frame' % up)
        for k in range(5):
            if b[k*20] > p[k*20] + 1: s.hit('soft-level-jump', '%s %d -> %d' % (NAMES[k], p[k*20], b[k*20]))
    def persistless(s, r, d): s.hit(r, d)
    def menu_exit(s, b):
        q, n, bag = s.menu; g = s.bag(b)
        if s.reloaded(b): return
        up = [hex(x) for x in set(g) if g.count(x) > bag.count(x)]
        if up: s.hit('menu-item-gain', 'item count went up in the menu: %s' % up)
        a, c = s.gear(q), s.gear(b); up = [hex(x) for x in set(c) if c.count(x) > a.count(x)]
        if up: s.hit('menu-gear-gain', 'gear count went up in the menu: %s' % up)
        if s.e.iram[0x32] != n: s.hit('menu-party', 'party size %d -> %d' % (n, s.e.iram[0x32]))
    def moved(s, a, r):
        s.recent = (s.recent + [r])[-8:]
        if r > 0x1FF: s.hit('room-id', 'room %X' % r)
        elif 0x1FE not in (a, r) and r not in s.moves['moves'].get(str(a), []) and r not in s.any and not s.reloaded(s.prev): s.hit('soft-room-move', 'room %X -> %X not in exit or warp tables' % (a, r))
    def canary(s):
        now = s.regions()
        for i, (n, o, m) in enumerate(zip(now, s.base, s.cold)):
            x = (n ^ o) & m
            if x: a = ((x & -x).bit_length() - 1) // 8; s.hit('soft-cold-write', '%s+%05X changed, %d bytes' % (('wram', 'bwram', 'iram')[i], a, sum(1 for c in x.to_bytes(0x20000, 'little') if c)))
def responsive(e, r):
    """Soft-lock test on a throwaway copy: does ANY input change anything within ~40 s? Returns True if the game answers."""
    st = e.save(); x0 = (e.pos(), e.room(), e.wram[0xB], e.in_battle(), C.string_at(ptr(e.wram, S), 0xB5)); ok = False; seen = set()
    for i in range(60):
        for k, n in ((r.choice('AABXS'), 4), ('', 16), (r.choice('UDLR'), 20)): e.step(k, n)
        now = (e.pos(), e.room(), e.wram[0xB], e.in_battle(), C.string_at(ptr(e.wram, S), 0xB5)); seen.add(now)
        if now != x0 and len(seen) > 4: ok = True; break
    e.load(st); return ok
