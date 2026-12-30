# Disproof test for the paper route: keep only moves whose swap room AND event are reachable before Bowser joins
# (party 3 or fewer), then rerun the backward search. Generous on purpose: story order and event branches are ignored.
# Run with SMRPG_Stuff\.venv python (needs numpy for out/mv.pkl).
import sys, io, pickle, time, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    import acc
    src_back = open('back.py').read()
    B = {'__name__': 'back'}; exec(compile(src_back, 'back', 'exec'), B)
L = acc.L
EARLY_STOPS = [8, 9, 10, 11, 14, 15, 16, 17, 18, 19, 20, 24, 25, 26, 52]
LATE = ('Volcano', 'Nimbus', 'Factory', 'Bean Valley', 'Monstro', "Land's End", 'Seaside', 'CREDITS', 'Belome Temple',
        'Sunken', 'Keep', 'Sea,', 'Star Hill', 'Culex', 'Marrymore', 'Booster Hill', 'Casino', 'Smithy', 'during Mac')
def late(r): return any(x in L[r] for x in LATE) or ('Booster Tower' in L[r] and 'Entrance' not in L[r])
q = []
for n in EARLY_STOPS:
    o = 0x3EF830 + 16 * n
    q += list(acc.warps((acc.b[o+4] | acc.b[o+5] << 8) & 0xFFF))
rooms = set()
while q:
    l = q.pop()
    if l in rooms or l > 509 or late(l): continue
    rooms.add(l)
    for x in acc.R.exits(l):
        if x['type'] == 0: q.append(x['dest'])
    for ev in acc.hosts(l): q += list(acc.warps(ev))
host = {}
for l in rooms:
    for ev, how in acc.hosts(l).items():
        for c in acc.closure(ev): host.setdefault(c, []).append((l, how, ev))
ops, src = B['ops'], B['src']
F = {}
for S, mv in ops.items():
    F[S] = {}
    for k, w in mv.items():
        w2 = [(r, c, v) for r, c, v in w if src[r][0] in rooms and v in host]
        if w2: F[S][k] = w2
print('rooms before Bowser', len(rooms), 'events', len(host))
print('moves left per block', {S: (len(F[S]), len(ops[S])) for S in F})
if __name__ == '__main__':
    pickle.dump((F, src, rooms, host), open('../out/early.pkl', 'wb'))
    G = B['G']; T = time.time()
    # start values: what each block holds now on the presets the earlier attempt used (preset 15)
    for S, start in B['start'].items():
        s0 = B['le'](start)
        # bits of the five key bytes any early move can set / clear
        a = b = 0
        for x, y in F[S]: a |= x; b |= y
        res = []
        for nm, (M, V) in G.items():
            stuck = (s0 ^ V) & M & ~((a & V) | (b & ~V))
            res.append((bin(stuck).count('1'), nm, stuck))
        res.sort()
        print(S, start, 'goals with no bit out of reach:', [r[1] for r in res if r[0] == 0][:8], 'best misses', res[0][0], res[0][1])
