"""bot.py : input generators. Each yields (buttons, frames). NormalBot plays like a person; the others are odd on purpose."""
import random
class NormalBot:
    """Walks, runs, jumps, talks, fights (attack/defend/special/item), opens the menu now and then, one button at a time."""
    def __init__(s, seed): s.r = random.Random(seed); s.d = 'R'
    def next(s, e, mode):
        r = s.r; p = r.random()
        tap = lambda b, w: [(b, r.randint(3, 6)), ('', w)]
        if mode == 'battle' and p < .45:      # a whole command, chosen the way a person does: attack, special or item, then target
            k = r.choice('AAYYX'); o = []
            for _ in range(r.randint(2, 4)): o += tap(k, r.randint(30, 45))      # taps before the command ring is up are lost, so repeat
            if k != 'A' and r.random() < .5: o += tap(r.choice('DDU'), 15)
            return o + tap('A', r.randint(25, 45)) + tap('A', r.randint(60, 160))
        if mode == 'field' and p > .955:      # a whole menu visit: open, pick a page, do a few things there, back out
            o = tap('X', 95)
            page = r.choice((0, 0, 1, 2, 2, 2, 3, 3, 4, 5, 6)); down = lambda n, w=18: [x for _ in range(n) for x in tap('D', w)]
            o += down(page) + tap('A', 80)
            if page == 0: o += down(r.randint(0, 12)) + tap('A', 45) + down(r.randint(0, 2)) + tap('A', 60)                       # use an item
            elif page == 2: o += down(r.randint(0, 2)) + tap('A', 60) + down(r.randint(0, 1)) + tap('A', 60) + down(r.randint(0, 2)) + tap('A', 70)   # heal
            elif page == 3: o += down(r.randint(0, 8)) + tap('A', 45) + down(r.randint(0, 3)) + tap('A', 60)                      # equip
            else:
                for _ in range(r.randint(2, 6)): o += tap(r.choice('DDUAA'), r.randint(30, 60))
            return o + tap('B', 60) * 4
        if mode == 'battle':
            b = 'A' if p < .8 else r.choice('YXBUDLR') if p < .97 else 'B'
            return [(b, r.randint(3, 6)), ('', r.randint(14, 40))]
        if mode == 'menu':
            b = r.choice('UDUDAAALRBB') if p < .97 else 'X'
            return [(b, r.randint(3, 6)), ('', r.randint(18, 60))]
        if p < .03: return [('X', 4), ('', 90)]
        if p < .22: return [('A', 4), ('', r.randint(16, 40))]
        if r.random() < .35: s.d = r.choice(['U', 'D', 'L', 'R', 'UL', 'UR', 'DL', 'DR'])
        run = 'Y' if r.random() < .5 else ''
        if p < .40: return [(s.d + run, 8), (s.d + run + 'B', r.randint(8, 20)), (s.d + run, 20)]
        return [(s.d + run, r.randint(20, 90))]
class MenuFuzz:
    """Pause menu only: random buttons 1-3 frames, 0-20 apart, with mash bursts of one button."""
    def __init__(s, seed): s.r = random.Random(seed); s.res = None; s.last = 'A'
    def next(s, e, mode):
        res = bytes(e.wram[0x1F800 + 0x64:0x1F800 + 0xB5]); hot = s.res is not None and res != s.res and mode == 'menu'; s.res = res
        if hot and s.r.random() < .5: return [(s.last, 2), ('', s.r.randint(8, 40))] * s.r.randint(5, 40)   # the last press changed items, coins or FP: do it again, many times
        o = s.pick(e, mode); s.last = o[0][0]; return o
    def pick(s, e, mode):
        r = s.r
        if mode == 'battle': return [(r.choice('AAAB'), 3), ('', 12)]
        if mode != 'menu': return [('X', 3), ('', 40)]
        p = r.random(); b = r.choice('UDUDUDLRAAAABXYlrS')
        if p < .1: return [(b, r.randint(1, 3)), ('', r.randint(4, 14))] * r.randint(5, 40)
        if p < .16: return [(''.join(set(r.choice('UDLRABXYlrSE') for _ in range(2))), r.randint(1, 3)), ('', r.randint(0, 20))]
        return [(b, r.randint(1, 3)), ('', r.choice((0, 2, 5, 10, 20, 30)))]
class WildFuzz:
    """Everything everywhere: chords, 1-frame taps, menu on odd frames, impossible d-pad pairs left out (HUMAN pad)."""
    def __init__(s, seed): s.r = random.Random(seed); s.d = 'R'
    def next(s, e, mode):
        r = s.r; p = r.random()
        if p < .12:
            b = r.choice('ABXYAB'); return [(b, r.randint(1, 3)), ('', r.randint(1, 12))] * r.randint(3, 25)
        if r.random() < .3: s.d = r.choice(['', 'U', 'D', 'L', 'R', 'UL', 'UR', 'DL', 'DR'])
        k = ''.join(x for x in 'ABXYlrSE' if r.random() < (.22 if x in 'ABXY' else .05))
        return [(s.d + k, r.choice((1, 1, 2, 3, 6, 12, 30, 60))), (s.d if r.random() < .5 else '', r.randint(0, 20))]
class BattleFuzz:
    """Fights: any button or direction, single taps, bursts of one button and two at once. No button is favoured."""
    def __init__(s, seed): s.r = random.Random(seed)
    def next(s, e, mode):
        r = s.r; p = r.random(); b = r.choice('ABXYUDLRlr')
        if mode != 'battle': return [('A', 3), ('', 12)]
        if p < .2: return [(b, r.randint(1, 3)), ('', r.randint(4, 30))] * r.randint(3, 20)
        if p < .3: return [(b + r.choice([x for x in 'ABXYUDLRlr' if x != b]), r.randint(1, 3)), ('', r.randint(0, 20))]
        return [(b, r.randint(1, 3)), ('', r.choice((2, 6, 12, 20, 30, 45)))]
BOTS = dict(battle=BattleFuzz, normal=NormalBot, menu=MenuFuzz, wild=WildFuzz)
