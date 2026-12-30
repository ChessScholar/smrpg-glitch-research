# who can start each event of the paper route, and what gates the object command inside it
import sys, io, contextlib
sys.path.insert(0, '.')
import smrpg_events as E, smrpg_static as S, json
from paths import ROMS
L = json.load(open('names.json'))['LevelNames']
EVS = [int(x) for x in sys.argv[1:]] or [381, 1428, 378, 384, 2339, 3134, 1584, 1783]
def load(tag):
    R = S.Rom(ROMS[tag]); D = {}
    def dec(ev):
        if ev not in D:
            try: D[ev] = E.decode_event(R, ev)[2]
            except Exception: D[ev] = []
        return D[ev]
    return R, dec
def raw(o): return bytes.fromhex(o['raw'].replace(' ', ''))
def calls(o):
    r = raw(o)
    if r[0] in (0xD0, 0xD1, 0x40, 0x44, 0x45) and len(r) > 2: return (r[1] | r[2] << 8) & 0xFFF
    if r[0] == 0xFD and len(r) > 3 and r[1] == 0x46: return (r[2] | r[3] << 8) & 0xFFF
def shows(o):
    r = raw(o)
    if r[0] == 0xF2 and len(r) > 2:
        w = r[1] | r[2] << 8; return (w & 0x1FF, ((w >> 9) & 0x3F) - 20, w >> 15)
if __name__ == '__main__':
    R, dec = load('JP')
    callers = {}
    for ev in range(4096):
        for o in dec(ev):
            t = calls(o)
            if t is not None: callers.setdefault(t, set()).add(ev)
    hosts = {}
    for l in range(510):
        try: m, en, fs = R.fields(l)
        except Exception: continue
        if en is None: continue
        hosts.setdefault(en & 0xFFF, []).append((l, 'entry'))
        for f in fs: hosts.setdefault(f['event'], []).append((l, 'floor'))
        for n in R.npcs(l):
            if True:
                for i in n['instances']:
                    if 'event' in i: hosts.setdefault(i['event'], []).append((l, 'npc%s' % n['engage']))
    def up(ev, seen):
        out = [(ev,) + h for h in hosts.get(ev, [])]
        for c in callers.get(ev, []):
            if c not in seen: seen.add(c); out += up(c, seen)
        return out
    for ev in EVS:
        print('=== event', ev, 'callers', sorted(callers.get(ev, [])))
        h = up(ev, {ev})
        for via, room, how in sorted(set(h))[:14]: print('   host via %d room %03X %s %s' % (via, room, how, L[room][:34]))
        for o in dec(ev)[:40]:
            r = raw(o)
            print('   ', o['off'] if 'off' in o else '', r.hex(), str(o.get('text') or o.get('name') or '')[:60], ('SHOW room %03X obj %d set %d' % shows(o)) if shows(o) else '')
