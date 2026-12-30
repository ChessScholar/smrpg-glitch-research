# rooms and unconditional-ish events reachable from the card's map stops, no new map paths
import sys; sys.path.insert(0,'.')
import smrpg_events as E, smrpg_static as S, json
from paths import ROMS
import io,contextlib
sys.path.insert(0,'/')
LOCS=[2,3,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]
R=S.Rom(ROMS['US']); b=R.b; D={}
def dec(ev):
    if ev not in D:
        try: D[ev]=[(o,bytes.fromhex(o['raw'].replace(' ',''))) for o in E.decode_event(R,ev)[2]]
        except Exception: D[ev]=[]
    return D[ev]
def closure(ev,deep=True):
    s={ev}; q=[ev]
    while q:
        for o,r in dec(q.pop()):
            t=None
            if r[0] in(0xD0,0xD1,0x40,0x44,0x45) and len(r)>2: t=(r[1]|r[2]<<8)&0xFFF
            if r[0]==0xFD and len(r)>3 and r[1]==0x46: t=(r[2]|r[3]<<8)&0xFFF
            if t is not None and t not in s: s.add(t); q.append(t)
    return s
def warps(ev): return {r[1]|(r[2]&1)<<8 for x in closure(ev) for o,r in dec(x) if r[0]==0x68}
def hosts(l):
    m,en,fs=R.fields(l); 
    if en is None: return {}
    h={en&0xFFF:'entry'}
    for f in fs: h.setdefault(f['event'],'floor(%d,%d)'%(f['x'],f['y']))
    for n in R.npcs(l):
        if n['engage']==0:
            for i in n['instances']: h.setdefault(i['event'],'npc')
    return h
rooms=set(); q=[]
for n in LOCS:
    o=0x3EF830+16*n
    if not b[o+3]&0x40: q+=list(warps((b[o+4]|b[o+5]<<8)&0xFFF))
while q:
    l=q.pop()
    if l in rooms or l>509: continue
    rooms.add(l)
    for x in R.exits(l):
        if x['type']==0: q.append(x['dest'])
    for ev in hosts(l): q+=list(warps(ev))
L=json.load(open('names.json'))['LevelNames']
if __name__=='__main__':
    print(len(rooms)); print([('%03X'%r,L[r][:26]) for r in sorted(rooms)])
