# for one replayed route: which live memory words each swap depends on
import sys, io, contextlib, re
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    import sim
def where(a):
    return '40:%04X' % (a - 0x17000 + 0x3000 - 0x80*(236-235) - 0 if False else 0) 
buf = io.StringIO()
with contextlib.redirect_stdout(buf): sim.run(sys.argv[1])
for line in buf.getvalue().splitlines():
    m = re.search(r'room (\w+) swap spot (\d+) with (\d+); event (\d+)', line)
    if not m: continue
    A, s, d, ev = int(m[1], 16), int(m[2]), int(m[3]), int(m[4])
    for rm, o, st in sim.shows(ev):
        if rm // 64 != d - 171: continue
        k = rm % 64 * 2; t = sim.M[A][0x80*s+k:0x80*s+k+2]; v = t[0] | t[1] << 8; byte = 0x2D20 + (v + o) // 8
        if byte in sim.ADDR:
            adr = ('40:%04X' % (0x2000 + (s-203)*0x80 + k)) if s >= 203 else ('spot %d +%02X' % (s, k))
            print('event %d: needs %s = %04X; %s bit %d of %04X' % (ev, adr, v, 'sets' if st else 'clears', (v+o) % 8, byte + 0x4000))
