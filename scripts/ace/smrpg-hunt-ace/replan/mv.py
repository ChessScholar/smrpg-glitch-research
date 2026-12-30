# all moves (source block from any room, event with object commands) that touch the parked blocks' five key bytes. numpy, all rooms, all events
import sys,pickle,time,glob; T=time.time(); sys.argv=['x','JP']
import numpy as np, acc
from collections import defaultdict
M={}; SKIP={0x45}
for f in glob.glob('../out/rooms_JP_*.pkl'): M.update({k:v[1] for k,v in pickle.load(open(f,'rb')).items() if k not in SKIP and v[0] not in SKIP})
EV={}
for ev in range(4096):
    x=[]
    for o,r in acc.dec(ev):
        if r[0]==0xF2 and len(r)>2:
            w=r[1]|r[2]<<8; ob=(w>>9)&0x3F
            if ob>=20: x.append((w&0x1FF,ob-20,w>>15))
    if x: EV[ev]=x
print('events',len(EV),'rooms',len(M),round(time.time()-T,1),flush=True)
src=[s for s in range(3,256) if not(171<=s<=202) and not(243<=s<=248)]; uniq={}
for A,m in M.items():
    for s in src:
        b=m[0x80*s:0x80*s+0x80]
        if len(b)==0x80 and b not in uniq: uniq[b]=(A,s)
keys=list(uniq); W=np.frombuffer(b''.join(keys),'<u2').reshape(-1,64).astype(np.int32); print('different source blocks',len(keys),flush=True)
BL=(230,232,233,234,235,236,237,238); idx=np.full(0x10200,-1,np.int32)
for i,S in enumerate(BL):
    B=(S-203)*128-0xD20
    for j,off in enumerate((1,0x20,0x21,0x22,0x23)):
        for b in range(8): idx[(B+off)*8+b]=i*40+j*8+b
ops={S:{} for S in BL}
for ev,x in EV.items():
    for c in {rm//64 for rm,_,_ in x}:
        y=[(rm%64,o,st) for rm,o,st in x if rm//64==c]; H=np.stack([idx[W[:,k]+o] for k,o,st in y],1); rows=np.nonzero((H>=0).any(1))[0]
        for r in rows:
            a={}; 
            for (k,o,st),h in zip(y,H[r]):
                if h>=0:
                    S=BL[h//40]; q=1<<(int(h)%40); sc=a.setdefault(S,[0,0])
                    if st: sc[0]|=q; sc[1]&=~q
                    else: sc[1]|=q; sc[0]&=~q
            for S,(p,q) in a.items(): ops[S].setdefault((p,q),[]).append((int(r),c,ev))
pickle.dump((ops,[uniq[k] for k in keys]),open('../out/mv.pkl','wb')); print({S:len(v) for S,v in ops.items()},round(time.time()-T,1))
