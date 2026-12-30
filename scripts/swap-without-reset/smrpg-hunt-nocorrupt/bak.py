# While a fight runs the field memory (story flags included) is parked in WRAM 7F:5000-76EF. Does anything change it before it is copied back?
from lab import *
import glob,random,sys,time
part,parts=int(sys.argv[1]),int(sys.argv[2]); T=time.time()
e=emu('JP'); fs=sorted(glob.glob(os.path.join(STATES,'JP_*b*_*.st')))[part::parts]; random.seed(100+part); hits={}; n=0; done=0; free={}
B=0x15000; E1=0x176F0
for f in fs:
    if time.time()-T>50: break
    s=pickle.load(open(f,'rb')); s=s if not isinstance(s,dict) else s.get('state',s); e.load(s); e.step('',1); b0=e.wram[0xB]
    if b0!=0xC2: continue
    ref=bytes(e.wram[B:E1]); w0=bytes(e.wram[0x10000:0x20000]); done+=1
    for k in range(110):
        e.step(random.choice(['A','A','A','Y','X','B','L','D','']),2); e.step('',6); n+=8
        if e.wram[0xB]!=0xC2: break
        cur=bytes(e.wram[B:E1])
        if cur!=ref:
            d=[i for i in range(len(ref)) if cur[i]!=ref[i]]; hits.setdefault(os.path.basename(f),(k,'%04X-%04X'%(0x5000+d[0],0x5000+d[-1]),len(d),(cur[0x2062],ref[0x2062]))); break
    w1=bytes(e.wram[0x10000:0x20000])
    if e.wram[0xB]==0xC2:
        for p in range(0,0x10000,0x100):
            if w1[p:p+256]!=w0[p:p+256]: free[p]=free.get(p,0)+1
print('part',part,'states',done,'frames',n,'hits',len(hits),dict(list(hits.items())[:8])); print('  7F pages changed in fights:',' '.join('%02X'%(p>>8) for p in sorted(free)))
