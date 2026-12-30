# where is the main fight code when the frame interrupt hits? log the interrupted address each frame (hook in the emulator's ROM copy, free space C2:FA00; log goes to 40:31F0, thrown away after a fight)
from packs import *
import collections,pickle
H=bytes.fromhex('c220'+'48'+'a304'+'8ff03140'+'a305'+'8ff13140'+'aff43140'+'1a'+'8ff43140'+'68'+'5c5606c2')
def hook(e):
    R=e.R
    for i,v in enumerate(H): R[0x2FA00+i]=v
    if bytes(e.wram[8:12])==bytes.fromhex('5c5606c2'): e.wram[9],e.wram[10],e.wram[11]=0x00,0xFA,0xC2; return True
    return bytes(e.wram[8:12])==bytes.fromhex('5c00fac2')
def pc(e): b=e.bwram; return b[0x31F2]<<16|b[0x31F1]<<8|b[0x31F0]
RNG=[(0xC0000E,0xC00070),(0xC06AE6,0xC06B75),(0xC205EB,0xC20625),(0xC2B2C6,0xC2B310),(0xC10E02,0xC10E1C)]
isr=lambda p:any(a<=p<b for a,b in RNG)
if __name__=='__main__':
    a,b,lim,tmax=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); e=new(); s=state('JP',25); random.seed(a); T=time.time(); H1=collections.Counter(); hits=[]; fr=0; late=0; nf=0
    for pack in range(a,b):
        if time.time()-T>tmax: print('stopped at pack',pack); break
        if not prep(e,s,pack,4,0): continue
        e.step('',30); 
        if not hook(e): print(pack,'no hook',bytes(e.wram[8:12]).hex()); continue
        nf+=1; f=0; last=None
        while f<lim and e.wram[0xB]==0xC2:
            bt=random.choice(['A','A','A','Y','X','B','','','','','D','R'])
            for q in range(10):
                e.step(bt if q<2 else '',1); f+=1; fr+=1
                if e.wram[0xB]!=0xC2: break
                p=pc(e); H1[p]+=1
                if isr(p): hits.append((pack,f,hex(p)))
    print('fights',nf,'frames',fr,'%d s'%(time.time()-T)); wait=[p for p in H1 if 0xC202D0<=p<0xC20300]
    tot=sum(H1.values()); print('in the wait loop %.1f%%'%(100*sum(H1[p] for p in wait)/tot),'other places',len(H1)-len(wait)); print('top',[(hex(p),n) for p,n in H1.most_common(14)])
    print('INSIDE random number code',len(hits),hits[:25])
    pickle.dump((H1,hits),open('../out/race_%d.pk'%a,'wb'))
