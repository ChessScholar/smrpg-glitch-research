# many arrival bags, same steps. nav paths are remembered so that each run is quick
import nav as NV, rt1, shop, pickle, os
from rt1 import *
_n=NV.nav; C='../out/navcache.pkl'; K=pickle.load(open(C,'rb')) if os.path.exists(C) else {}; ST_=[0,0]
def cnav(e,goal,tx=None,**k):
    G=(lambda e: e.room()==goal) if isinstance(goal,int) else goal
    key=(e.room(),e.pos(),goal if isinstance(goal,int) else 'f',tx); s=e.save()
    if key in K:
        r=e.room()
        for q,f in K[key]:
            for _ in range(f):
                e.step(q,1)
                if e.room()!=r or mode(e)!=0xC0: break
            if G(e): ST_[0]+=1; return K[key]
        e.load(s)
    p=_n(e,goal,tx,**k); ST_[1]+=1
    if p: K[key]=p
    return p
import mk
for m in (NV,rt1,shop,mk): m.nav=cnav
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); IT=[0x6f,0x70,0x71,0x72,0x90,0x83,0x60,0x61,0x63,0x64,0x66,0x67,0x68,0x69,0x6b,0x73,0x7f,0x9a,0x99]; GE=[0x14,0x07,0x26,0x2b,0x36,0x4a,0x50,0x17,0x0b,0x3a]
    for sd in range(a,b):
        R=random.Random(sd); it=[R.choice(IT) for _ in range(R.randint(0,27))]; ge=[R.choice(GE) for _ in range(R.randint(0,20))]; c=R.randint(216,999)
        e=new(None); ld(e,'u_sroom'); bagset(e,ge,it,c); o=[]
        try: O,N=routine(e,lambda *x:o.append(' '.join(map(str,x))))
        except Exception as x: o.append('FAILED %r room %X %s'%(x,e.room(),e.pos()))
        print(sd,'gear',len(ge),'items',len(it),'bombs',sum(x in(0x6f,0x71,0x72,0x90) for x in it),'arrive',c,*o,'nav',ST_,flush=True); pickle.dump(K,open(C,'wb'))
