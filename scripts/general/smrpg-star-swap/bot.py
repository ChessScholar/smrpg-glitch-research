"""bot.py : input generators. Each yields (buttons, frames). NormalBot plays like a person; the others are odd on purpose."""
import random
class NormalBot:
    """Walks, runs, jumps, talks, fights (attack/defend/special/item), opens the menu now and then, one button at a time."""
    def __init__(s, seed): s.r = random.Random(seed); s.d = 'R'
    def next(s, e, mode):
        r = s.r; p = r.random()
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
    def __init__(s, seed): s.r = random.Random(seed)
    def next(s, e, mode):
        r = s.r
        if mode == 'battle': return [(r.choice('AAAB'), 3), ('', 12)]
        if mode != 'menu': return [('X', 3), ('', 40)]
        p = r.random(); b = r.choice('UDUDUDLRAAAABXYlrT')
        if p < .1: return [(b, r.randint(1, 3)), ('', r.randint(4, 14))] * r.randint(5, 40)
        if p < .16: return [(''.join(set(r.choice('UDLRABXYlrTE'.replace('T', 'S')) for _ in range(2))), r.randint(1, 3)), ('', r.randint(0, 20))]
        return [(b.replace('T', 'S'), r.randint(1, 3)), ('', r.choice((0, 2, 5, 10, 20, 30)))]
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
BOTS = dict(normal=NormalBot, menu=MenuFuzz, wild=WildFuzz)
