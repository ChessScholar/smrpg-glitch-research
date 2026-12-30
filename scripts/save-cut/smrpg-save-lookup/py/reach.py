# What can a file reach without any scripted fight? flags() -> rooms and world map stops
import pickle
from lib import *
N_,INV=pickle.load(open(H+'/data/graph.pkl','rb'))
NL={v:i for i,(k,v) in enumerate(INV) if k=='L'}; NW={v:i for i,(k,v) in enumerate(INV) if k=='W'}
BAN=set()
def setban(events): 
    """script addresses to treat as walls"""
    BAN.clear(); BAN.update(i for i,(k,v) in enumerate(INV) if k=='A' and v in events)
def reach(rm,fl,want=None):
    """rm start room, fl = bytes 430-48F (flags 7040-709F). Returns (set of rooms, set of map stops, node parents)"""
    V=[1<<(fl[i>>3]>>(i&7)&1) for i in range(768)]           # bit0: can be off, bit1: can be on
    for i in range(0x20): V[i]|=1                             # 7040-7043 are cleared by the game all the time
    wait={}; par={}; q=[NL[rm]] if rm in NL else []; 
    for x in q: par[x]=-1
    while q:
        x=q.pop()
        if x in BAN: continue
        wr,pl,co=N_[x]
        for f,v in wr:
            if f<0: continue
            m=1<<v
            if not V[f]&m:
                V[f]|=m
                for t,fr in wait.pop((f,v),()):
                    if t not in par: par[t]=fr; q.append(t)
        for t in pl:
            if t not in par: par[t]=x; q.append(t)
        for f,v,t in co:
            if t in par: continue
            if V[f]>>v&1: par[t]=x; q.append(t)
            else: wait.setdefault((f,v),[]).append((t,x))
    L={INV[i][1] for i in par if INV[i][0]=='L'}; W={INV[i][1] for i in par if INV[i][0]=='W'}
    return L,W,par
def path(par,node):
    out=[]; k=node
    while k!=-1:
        a=INV[k]
        if a[0]!='A': out.append(rname(a[1])+' (%X)'%a[1] if a[0]=='L' else 'map: '+G['maps'][a[1]])
        k=par[k]
    return ' <- '.join(out)
