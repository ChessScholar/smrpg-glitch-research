# replay a found route on paper with the whole table and every object command of each event (catches side writes)
import sys, io, pickle, glob, json, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    import acc
res, moves, src, host = pickle.load(open('../out/plans.pkl', 'rb'))
L = json.load(open('names.json'))['LevelNames']
M = {}
for f in glob.glob('../out/rooms_JP_*.pkl'): M.update({k: v[1] for k, v in pickle.load(open(f, 'rb')).items()})
ADDR = [0x3081, 0x30A0, 0x30A1, 0x30A2, 0x30A3]
def shows(ev):
    for o, r in acc.dec(ev):
        if r[0] == 0xF2 and len(r) > 2:
            w = r[1] | r[2] << 8
            if ((w >> 9) & 0x3F) >= 20: yield w & 0x1FF, ((w >> 9) & 0x3F) - 20, w >> 15
def apply(mem, table, ev):
    mem = dict(mem)
    for rm, o, st in shows(ev):
        t = table[rm // 64]; k = rm % 64 * 2; n = (t[k] | t[k+1] << 8) + o; a = 0x2D20 + n // 8
        if a in mem: mem[a] = mem[a] | 1 << n % 8 if st else mem[a] & ~(1 << n % 8) & 255
    return mem
def run(want, start=None):
    for n, nt, name, s0, order in res:
        f = s0
        for i in order: a, b, _ = moves[i]; f = (f | a) & ~b
        fin = f.to_bytes(5, 'little')
        if fin.hex() != want: continue
        base = M[0x151]
        table = {c: base[0x80*(171+c):0x80*(172+c)] for c in range(8)}
        mem = dict(zip(ADDR, s0.to_bytes(5, 'little'))); exp = s0; log = []
        for i in order:
            a, b, (kind, w) = moves[i]; exp = (exp | a) & ~b
            want_b = exp.to_bytes(5, 'little')
            if kind == 'flag': mem = dict(zip(ADDR, want_b)); log.append('story flag, event %d' % w); continue
            for x, c, ev in sorted(w, key=lambda t: -len(host[t[2]])):
                A, s = src[x]; t2 = dict(table); t2[c] = M[A][0x80*s:0x80*s+0x80]
                m2 = apply(mem, t2, ev)
                if bytes(m2[q] for q in ADDR) == want_b:
                    table, mem = t2, m2; h = host[ev][0]
                    log.append('in room %03X swap spot %d with %d; event %d, started in room %03X %s (%s) -> %s' % (A, s, 171+c, ev, h[0], h[1], L[h[0]][:30], want_b.hex())); break
            else: log.append('MISMATCH: no way gives %s cleanly, have %s' % (want_b.hex(), bytes(mem[q] for q in ADDR).hex())); break
        print('start', s0.to_bytes(5, 'little').hex(), 'goal bytes', want); print('\n'.join('  ' + l for l in log)); return
for w in sys.argv[1:]: run(w)
