# Exact and instant version of the search. Working backwards, each move only removes bits that still need to be right,
# which never blocks another move. So taking every compatible move gives the smallest possible requirement:
# a goal is reachable from a start value if and only if that start already matches what is left.
import sys, io, pickle, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    head = open('bfs.py').read().split("moves = list(F[S])")[0]
    g = {}; exec(head, g)
B, F, src, host, starts, natural, S = (g[k] for k in ('B', 'F', 'src', 'host', 'starts', 'natural', 'S'))
spec = B['spec']
moves = [(a, b, ('table', w)) for (a, b), w in F[S].items()] + [(a, b, ('flag', ev)) for (a, b), ev in natural.items()]
goals = {}
for op in (0x4C, 0x20):
    for hi in list(range(0x00, 0x20)) + list(range(0x30, 0x38)) + list(range(0x60, 0x80)):
        goals['%02X xx %02X' % (op, hi)] = spec(id=0x66, op=op, hi=hi)
    goals['%02X 18-1F 42 (pads)' % op] = spec(id=0x66, op=op, lo=(0xF8, 0x18), hi=0x42)
goals.update(B['G'])
for lo in range(0x82, 0xA0, 2): goals['JML item bag %02X' % lo] = spec(id=0x66, op=0x5C, lo=lo, hi=0xF8, bk=0x7F)
def solve(M, V):
    used = []; more = True
    while more:
        more = False
        for i, (a, b, _) in enumerate(moves):
            if (a | b) & M and not (a & M & ~V) and not (b & M & V):
                M &= ~(a | b); used.append(i); more = True
    return M, used
def play(s0, order):
    for i in order: a, b, _ = moves[i]; s0 = (s0 | a) & ~b
    return s0
def plan(M, V, used, s0):
    order = used[::-1]
    for i in list(order):                       # drop moves that turn out not to be needed
        t = [j for j in order if j != i]
        if (play(s0, t) ^ V) & M == 0: order = t
    return order
res = []
for name, (M, V) in goals.items():
    left, used = solve(M, V)
    for s0 in starts:
        if not (s0 ^ V) & left:
            o = plan(M, V, used, s0); res.append((len(o), sum(moves[i][2][0] == 'table' for i in o), name, s0, o))
if __name__ == '__main__':
    print('moves', len(moves), 'goals', len(goals), 'reachable goals', len({r[2] for r in res}))
    res.sort(key=lambda r: (r[1], r[0]))
    pickle.dump((res[:300], moves, src, host), open('../out/plans.pkl', 'wb'))
    for r in res[:8]: print(r[0], 'moves,', r[1], 'table swaps |', r[2], '| start', r[3].to_bytes(5, 'little').hex(), 'preset', starts[r[3]][:3])
    if not res:
        miss = sorted((min(bin((s0 ^ V) & solve(M, V)[0]).count('1') for s0 in starts), n) for n, (M, V) in goals.items())
        print('closest', miss[:5])
