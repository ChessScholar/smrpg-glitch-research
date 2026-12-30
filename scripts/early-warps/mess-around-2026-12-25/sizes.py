"""sizes.py : nonsense party sizes and member numbers in a save file (FORCED). Same buttons for every value, compare with the normal file."""
import sys, pickle, os, time, hashlib
from loadlab import *
w=int(sys.argv[1]); k=int(sys.argv[2]); what=sys.argv[3]; n=int(sys.argv[4]); t0=time.time()
SCR=[('',120),('R',12),('',10),('X',2),('',80),('D',2),('',12),('A',2),('',40),('B',2),('',30),('B',2),('',80),('L',12),('',10),('B',2),('',60),('U',12),('',30)]
def snap(e): return dict(room=e.room(),party=bytes(e.iram[0x32:0x3C]),flags=bytes(e.bwram[0x3000:0x3100]),bag=bytes(e.wram[0x1F800:0x1F8B5]),
    list=bytes(e.wram[0x91B:0x925]),obj=bytes(e.bwram[0x2D20:0x2ECC]),box=bytes(e.bwram[0x3D80:0x3DC0]),pos=e.pos(),bank=e.wram[0xB])
def run(e,d,st):
    put(e,d,st); e.step('',200); S=[]
    for s in SCR: e.step(*s); S.append(snap(e))
    return S
def diff(a,b):
    o=[]
    for key in a:
        if a[key]!=b[key]:
            if isinstance(a[key],bytes): x=[i for i in range(len(a[key])) if a[key][i]!=b[key][i]]; o.append('%s@%s'%(key,','.join('%X:%02X>%02X'%(i,a[key][i],b[key][i]) for i in x[:6])+('+%d'%(len(x)-6) if len(x)>6 else '')))
            else: o.append('%s %s>%s'%(key,a[key],b[key]))
    return o
if __name__=='__main__':
    e=new(w); st=pickle.load(open(FS,'rb')); out=open(os.path.join(OUT,'load','%s_%d_%d.txt'%(what,n,w)),'w')
    d0=srm(n); base=run(e,d0,st)
    out.write('base %s\n'%{k:(v.hex() if isinstance(v,bytes) and len(v)<12 else '') for k,v in base[-1].items()})
    for v in range(256):
        if v%k!=w or time.time()-t0>75: continue
        d=srm(n)
        if what=='size': d[0x3C2]=v
        else: d[int(what,16)]=v
        S=run(e,d,st); first=None
        for i,(a,b) in enumerate(zip(base,S)):
            x=[q for q in diff(a,b) if not q.startswith('party')]
            if x: first=(i,x); break
        end=[q for q in diff(base[-1],S[-1]) if q.split('@')[0] in('flags','bag','obj','box','room ')or q.startswith('room') or q.startswith('bank')]
        out.write('%02X first %s | end %s\n'%(v,first,end)); out.flush()
    out.write('done %.0fs\n'%(time.time()-t0))
