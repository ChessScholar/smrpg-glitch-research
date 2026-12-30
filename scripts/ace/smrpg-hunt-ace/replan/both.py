# every spot in every forced-load room dump: id 66h with a jump at +20h, or id 67h with a jump at +10h
import pickle, glob, collections
OPS = {0x20,0x22,0x4C,0x5C,0x6C,0x7C,0x80,0x82,0xDC,0xFC}
M = {}
for f in glob.glob('../out/rooms_JP_*.pkl') or glob.glob('../../out/rooms_JP_*.pkl'):
    M.update({k: v[1] for k, v in pickle.load(open(f, 'rb')).items()})
hit = collections.defaultdict(list); ids = collections.Counter()
for r, m in M.items():
    for s in range(3, 256):
        b = m[0x80*s:0x80*s+0x80]
        if len(b) < 0x80 or b[1] not in (0x66, 0x67): continue
        ids[b[1]] += 1
        off = 0x20 if b[1] == 0x66 else 0x10
        if b[off] in OPS: hit[(s, b[1], b[off:off+4].hex())].append(r)
print('rooms', len(M), '| blocks with id', dict(ids), '| with a jump too', len(hit))
for k, v in sorted(hit.items())[:12]: print('  spot %d id %02X jump %s rooms %s' % (k[0], k[1], k[2], ['%03X' % x for x in v[:5]]))
