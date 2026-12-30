from h import *
from smrpg_static import Rom,parse_event
R=Rom(ROMS['JP'],'names.json'); 
E={ev:(lambda t:(t[0],t[2]))(parse_event(R,ev)) for ev in range(4096)}
homes={}
for L in range(510):
    try:
        for f in R.fields(L): homes.setdefault(f.get('event'),set()).add(L)
        for f in R.npcs(L): homes.setdefault(f.get('event'),set()).add(L)
    except Exception as x: err=x
def p16(c,i=1): return (c[i]|c[i+1]<<8)&0xFFF
import collections
H=collections.defaultdict(set)
def _walk(o,L,tag):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='event' and isinstance(v,int): H[v].add((tag,L))
            else: _walk(v,L,tag)
    elif isinstance(o,(list,tuple)):
        for x in o: _walk(x,L,tag)
for L in range(510):
    f=R.fields(L); _walk(f[2],L,'F'); H[f[1]].add(('Ent',L)); _walk(R.npcs(L),L,'N')
def callers(x):
    out=[]
    for ev,(b,cm) in E.items():
        for o,c in cm:
            if c[0] in(0xD0,0xD1,0x40,0x44,0x45) and p16(c)==x: out.append((ev,'%02X'%c[0]))
            elif c[0]==0xFD and c[1]==0x46 and p16(c,2)==x: out.append((ev,'FD46'))
            elif c[0]==0xFD and c[1]==0x3E and p16(c,3)==x: out.append((ev,'FD3E'))
    return out
def d(ev,n=40):
    b,cm=E[ev]; print('EV',ev,sorted(H[ev])[:8],'<-',callers(ev)[:10],' '.join('%04X:%s'%(o&0xffff,c.hex()[:30]) for o,c in cm[:n]))
def full(ev,lo=0,hi=70):
    b,cm=E[ev]; print('\nEV',ev,sorted(H[ev])[:6],'<-',callers(ev)[:8],'n=%d'%len(cm))
    print(' '.join('%04X:%s'%(o&0xffff,c.hex()[:16]) for o,c in cm[lo:hi]))
