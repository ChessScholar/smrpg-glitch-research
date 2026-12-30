# Exhaustive version of back.py for spot 236, early window only. Moves = table writes (out/early.pkl) plus the game's
# own set/clear/write commands on the same five bytes from early events. Starts = every value seen on any preset.
# Forward search over all reachable values, so "no goal" here is a real disproof of this move set.
import sys, io, pickle, time, contextlib, collections
import numpy as np
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    from loadlab import new
    from lab import state
    head = open('back.py').read().split("if __name__=='__main__':")[0]
    B = {}; exec(head, B)
F, src, rooms, host = pickle.load(open('../out/early.pkl', 'rb'))
S = 236; ADDR = [0x7081, 0x70A0, 0x70A1, 0x70A2, 0x70A3]
W = pickle.load(open('../out/writes.pkl', 'rb'))
e = new('mk'); starts = collections.defaultdict(list)
for n in range(55):
    try: e.load(state('JP', n))
    except Exception: continue
    v = bytes([e.bwram[a - 0x7000 + 0x3000] for a in ADDR])
    starts[int.from_bytes(v, 'little')].append(n)
natural = {}; other = collections.Counter()
for (a, bit, w), lst in W.items():
    for i, ad in enumerate(ADDR):
        if not (a <= ad < a + (2 if w == 2 else 1)): continue
        for ev, raw, how, val in lst:
            if ev not in host: continue
            if bit is not None and str(how) in ('set', 'clear'):
                q = 1 << (8 * i + bit); natural[(q, 0) if how == 'set' else (0, q)] = ev
            elif isinstance(val, int) and str(how) in ('set', 'write', 'const', 'value'):
                x = val >> (8 * (ad - a)) & 255
                natural[(x << 8 * i, (x ^ 255) << 8 * i)] = ev
            else: other[(hex(ad), str(how))] += 1
print('start values', {k.to_bytes(5, 'little').hex(): v[:4] for k, v in starts.items()})
print('natural moves', [(hex(a), hex(b), ev) for (a, b), ev in natural.items()][:20], len(natural), 'writes not modelled', dict(other))
moves = list(F[S]) + list(natural)
A = np.array([m[0] for m in moves], np.uint64); C = ~np.array([m[1] for m in moves], np.uint64)
goals = dict(B['G'])
for lo in range(0x82, 0xA0, 2): goals['JML item bag %02X' % lo] = B['spec'](id=0x66, op=0x5C, lo=lo, hi=0xF8, bk=0x7F)
def search(name, use_table=True):
    a = A if use_table else A[len(F[S]):]; c = C if use_table else C[len(F[S]):]
    fr = np.array(sorted(starts), np.uint64); seen = fr.copy(); d = 0; T = time.time()
    while len(fr) and len(seen) < 6_000_000 and time.time() - T < 200:
        for g, (M, V) in goals.items():
            hit = fr[(fr & np.uint64(M)) == np.uint64(V)]
            if len(hit): print(name, 'GOAL', g, 'after', d, 'moves', int(hit[0]).to_bytes(5, 'little').hex()); return
        nx = []
        for i in range(0, len(fr), 20000):
            nx.append(np.unique((fr[i:i+20000, None] | a) & c))
        nx = np.setdiff1d(np.unique(np.concatenate(nx)), seen, assume_unique=True)
        seen = np.union1d(seen, nx); fr = nx; d += 1
    ids = sorted({int(x) & 255 for x in seen})
    print(name, 'no goal. complete' if not len(fr) else 'no goal, STOPPED EARLY', 'values', len(seen), 'depth', d, 'id 66 ever', 0x66 in ids)
search('table moves + story flags')
