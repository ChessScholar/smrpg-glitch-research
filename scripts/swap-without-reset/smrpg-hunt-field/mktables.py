"""mktables.py : per room (JP 1.0) which events can run there, which story bits those events can write, where the room can lead, and whether someone can join.
Run from smrpg-hunt-nocorrupt/scripts (uses its script decoder). Writes tables.pk next to this file."""
import sys, os, pickle, bisect; HERE=sys.argv[1]; sys.path.insert(0,'.')
import smrpg_events as E, smrpg_static as S
from wm import D, rom
st=sorted((ops[0]['off'],i) for i,ops in D.items() if ops); ks=[a for a,_ in st]
def owner(a): return st[bisect.bisect_right(ks,a)-1][1]
nxt={}; W={}; warp={}; join=set(); acts={}
def wbits(ops):
    out=set()
    for o in ops:
        for a,b,w,how,v in o['w']:
            if not isinstance(a,int): continue
            for k in range(max(1,(w or 8)//8 if (w or 8)>=8 else 1)):
                for bit in (range(8) if b is None else (b,)): out.add((a+k,bit))
        b=bytes.fromhex(o['raw'])+b'\0\0\0\0'      # writes the decoder may not list: swaps and copies
        if b[0]==0xBD: out|={(0x7000+2*n+k,x) for n in b[1:3] for k in (0,1) for x in range(8)}
    return out
for i,ops in D.items():
    L=set(); 
    if ops:
        bank=ops[0]['off']&0xFF0000; r=bytes.fromhex(ops[-1]['raw'])
        if r[0] not in (0xFE,0xFF,0xD2,0xD0,0xFB): L.add(i+1)
        for o in ops:
            b=bytes.fromhex(o['raw'])+b'\0'*6; op=b[0]
            T=[c[0] for c in o['cond']]+([bank|b[1]|b[2]<<8] if op in (0xD2,0xD3) else [])
            L|={owner(a) for a in T if (a&0xFF0000)==bank}
            if op in (0xD0,0xD1,0x40,0x44,0x45): L.add((b[1]|b[2]<<8)&0xFFF)
            elif op==0xFD and b[1]==0x46: L.add((b[2]|b[3]<<8)&0xFFF)
            elif op==0xFD and b[1]==0x3E: L.add((b[3]|b[4]<<8)&0xFFF)
            elif op==0x68: warp.setdefault(i,set()).add(b[1]|(b[2]&1)<<8)
            elif op==0x4B: warp.setdefault(i,set()).add('map')
            elif op==0x36: join.add(i)
            if op in (0xF2,0xF3) or op<0x30 and b[1] in (0xF2,0xF3): pass
    nxt[i]=L-{i}; W[i]=wbits(ops)
W[3074]|={(0x7064,b) for b in range(4)}
GA=set()
for i in range(1024):
    try: GA|=wbits(E.decode_action(rom,i)[2])
    except Exception: pass
def close(s):
    s=set(s); q=list(s)
    while q:
        for j in nxt.get(q.pop(),()):
            if j not in s: s.add(j); q.append(j)
    return s
COMMON=close({80,3072,3073,3074,3076,3079})     # save block, boxes, star
R={}
for lv in range(510):
    m,en,fs=rom.fields(lv); ev=set() if en is None else {en&0xFFF}
    ev|={f['event'] for f in fs}|{it['event'] for g in rom.npcs(lv) for it in g['instances'] if 'event' in it}
    ev=close(ev)|COMMON; ex=set()
    for x in rom.exits(lv): ex.add(x['dest'] if x['type']==0 else 'map')
    for i in ev: ex|=warp.get(i,set())
    R[lv]=dict(ev=ev,bits=frozenset(b for i in ev for b in W.get(i,())),to=ex,join=bool(ev&join))
b=rom.b; mapev={0,17,78,79}      # 17 = an enemy touched Mario; the rest are the scripts of world map places
for n in range(57):
    o=0x3EF830+16*n
    if not b[o+3]&0x40: mapev|=close({(b[o+4]|b[o+5]<<8)&0xFFF})
print('map place scripts',sorted(mapev)[:80],len(mapev),'write swap:',any((0x7062,2) in W.get(i,()) for i in mapev))
pickle.dump(dict(R=R,GA=GA,W=W,nxt=nxt,mapev=mapev),open(os.path.join(HERE,'tables.pk'),'wb'))
b=(0x7062,2); print('rooms that can write 7062.2:',[r for r in R if b in R[r]['bits']],'movement scripts:',b in GA); print('avg events per room',sum(len(x['ev']) for x in R.values())/510,'movement bits',len(GA)); print('rooms where someone can join',[r for r in R if R[r]['join']])
