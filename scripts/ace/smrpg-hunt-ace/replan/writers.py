# every script command (events, action scripts, queues inside events) on JP 1.0 that writes byte $7001, $7010 or $7020
import sys, collections, pickle
sys.path.insert(0, '.')
import smrpg_events as E, smrpg_static as SS
from paths import ROMS
R = SS.Rom(ROMS['JP'])
T = (0x7001, 0x7010, 0x7020)
hits = collections.defaultdict(list); bad = []
for kind, n, f in (('ev', 4096, E.decode_event), ('act', 1024, E.decode_action)):
    for i in range(n):
        try: L = f(R, i)[2]
        except Exception: bad.append((kind, i)); continue
        for o in L:
            for addr, bit, width, how, val in o['w']:
                if bit is not None: continue
                for t in T:
                    if addr <= t < addr + width:
                        r = o['raw'].replace(' ', '')
                        op = r[:4] if r[:2] == 'fd' else r[:2]
                        hits[(t, kind, op, how, addr, width)].append((i, val, r))
pickle.dump(dict(hits), open('../out/writers.pkl', 'wb'))
print('unparsed', len(bad), bad[:8])
for k in sorted(hits, key=str):
    v = hits[k]
    vals = collections.Counter(str(x[1]) for x in v)
    print('%04X %s op %s %s base %04X w%d  n=%d ev=%s vals=%s' % (k[0], k[1], k[2], k[3], k[4], k[5], len(v), sorted({x[0] for x in v})[:6], str(vals.most_common(6))[:150]))
