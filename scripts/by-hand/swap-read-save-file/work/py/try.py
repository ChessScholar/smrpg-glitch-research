"""try.py CARD OUT N GAPSD JUMPSD SEED : tries like a person, one after the other on the same card, real mid-frame Resets, nothing aimed.
Each try: file select -> load slot 2 -> hold Up, B -> save over an old slot -> Reset at a random time -> boot. Card is put back (new copy) when no old slot is left.
Every try is one line: sess gapsd jumpsd B-frame height gap wait t cut result shown frames"""
from cam import *
from hook import Hook
import time,math,faulthandler
F=16.639; T7=29.26; PER=0.002566; BIG=2000000000; NEWSLOT=1
class Lab:
    def __init__(s,card,rng):
        s.e=new(); s.h=Hook(s.e); s.rng=rng; s.card=card; s.cpu=None; s.n=0; s.put()
    def st(s,k,n): s.e.step(k,n); s.n+=n
    def put(s):
        for i in range(0x2000): s.e.bwram[i]=s.card[i]
        s.e.lib.retro_reset()
    def tofs(s):
        e,r=s.e,s.rng; s.st('',r.randint(150,260))
        for i in range(80):
            s.st('S',r.randint(2,5)); s.st('',r.randint(5,12))
            if mode(e)==0xC3 and e.wram[0x92A] in (1,2) and e.wram[0x964]==0: break
        else: return False
        s.st('',r.randint(25,60)); return True
    def pick(s,sl):
        """move the cursor to a slot by looking at it"""
        e,r=s.e,s.rng
        for i in range(6):
            c=e.wram[0x929]+2*(e.wram[0x92A]-1)   # column + 2 * (upper or lower)
            if c==sl: return True
            k=('R' if sl&1 else 'L') if (c^sl)&1 else ('D' if sl&2 else 'U')
            s.st(k,r.randint(3,6)); s.st('',r.randint(12,25))
        return False
    def jump(s,sd):
        """A on the file is read on frame 1. returns the B frame that counted"""
        e,r=s.e,s.rng; s.st('A',a:=r.randint(2,6)); t=a; u=r.randint(5,150); s.st('',u); t+=u; c=246.5
        for rep in range(5):
            k=int(math.floor(r.gauss(c,sd))); 
            if k<=t: k=t+1
            s.st('U',k-1-t); b=r.randint(3,8); s.st('UB',b); t=k-1+b
            for i in range(90):
                if mode(e)!=0xC0: return k
                if i==20 and raw(e)[2]==0: break      # Mario didn't jump: the press came too early
                s.st('U',1); t+=1
            c+=64
        return None
    def ready(s):
        e=s.e
        for i in range(400):
            if mode(e)==0xC3 and e.wram[0x92A] in (1,2) and e.wram[0x964]==0: return True
            s.st('',1)
        return False
    def saveask(s,sl):
        """save menu: go to the slot, A, Up to hai. stops right before the last A"""
        e,r=s.e,s.rng
        if not s.ready(): return False
        s.st('',r.randint(8,40))
        if not s.pick(sl): return False
        if e.bwram[sl*0x800]==255: s.st('',r.randint(5,40)); return True      # empty slot: no question, the next A saves
        s.st('A',r.randint(3,6)); s.st('',r.randint(14,40)); s.st('U',r.randint(3,6)); s.st('',r.randint(12,40)); return e.wram[0x964]==1 and e.wram[0x92B]==0
    def hookon(s):
        if s.cpu is None:
            m=s.e.save(); s.e.step('',1); c=s.h.findcpu(); assert len(c)==1,c; s.cpu=c[0][0]; s.h.install(s.cpu,[t for t in s.h.tabs if t[1]==1536]); s.a,s.b=s.h.cnt; s.a.value=s.b.value=BIG; s.e.load(m)
        s.a.value=s.b.value=BIG
    def find(s,sl):
        """instruction number (2nd frame) at which bytes 000-3C6 are in the slot. looked up on a copy of the moment, then put back"""
        e=s.e; m=e.save(); p=sl*0x800+0x3C6; q=e.bwram[p]; e.bwram[p]=q^0x55; m2=e.save(); lo,hi=8500,11600; s.line=None
        while hi-lo>1:
            n=(lo+hi)//2; e.load(m2); s.b.value=s.a.value=BIG; e.step('A',1); s.a.value=n; e.step('A',1); v=s.h.vc(); s.a.value=BIG
            if e.bwram[p]!=q^0x55: hi=n; s.line=v
            else: lo=n
        e.load(m); return hi
    def reset(s,t,sl):
        """last A, then the real Reset t ms after the game reads it. returns cut byte or a word"""
        e=s.e; s.hookon(); N7=s.find(sl); f=int(t//F) if t>0 else 0; c=math.floor((t-(T7+(s.line-161)*.06352))/PER)+0x3C7
        if t<=0: e.lib.retro_reset(); return 'pre',N7
        for i in range(f): s.a.value=BIG; s.st('A' if i<4 else '',1)
        if f==1: n=N7+c-0x3C7
        else: n=int((t/F-f)*12000)
        s.a.value=max(1,n); s.st('A' if f<4 else '',1); s.a.value=BIG; e.lib.retro_reset(); return c,N7
def S(e,i): return bytes(e.bwram[i*0x800:i*0x800+0x7FE])
ok=lambda x:(sum(x[:0x7FC])+x[0x7FC]+256*x[0x7FD])&0xFFFF==0xFFFF
swap=lambda x:x[0x452]>>2&1
def main(cf,out,N,gsd,jsd,seed,mean=37.7,maxs=560,targets=(0,2,3)):
    card=open(cf,'rb').read()[:0x2000]; rng=random.Random(seed); L=Lab(card,rng); e=L.e; W=open(out,'a'); T=time.time()
    good=list(targets); fresh=[S(e,i) for i in range(4)]; done=0; sess=0; assert L.tofs()
    while done<N and time.time()-T<maxs:
        L.n=0; note=''
        if not good: L.put(); good=list(targets); sess+=1; L.tofs(); L.n=0; note='newcard'
        tg=good[0]
        if not L.pick(NEWSLOT): W.write('lost pick\n'); L.put(); L.tofs(); continue
        k=L.jump(jsd)
        if k is None or not L.saveask(tg): W.write('lost jump/menu %s\n'%k); e.lib.retro_reset(); L.tofs(); continue
        before=S(e,tg); height=e.wram[0x1F800+0x3D4]   # not known to the player
        g=rng.gauss(mean,gsd); w=rng.uniform(0,F); t=g-w; c,N7=L.reset(t,tg); 
        if not L.tofs(): W.write('no file select\n'); L.put(); L.tofs(); continue
        x=S(e,tg); r='early' if x==before else 'empty' if x[0]==255 or not ok(x) else 'late' if x==S(e,NEWSLOT) or not swap(x) else 'HIT' if swap(x) and x[0x3C2]==3 and 2 not in x[0x3C3:0x3C6] else 'other'
        if S(e,NEWSLOT)!=fresh[NEWSLOT]: r+='!slot2changed'
        W.write('%d %g %g %d %02X %.2f %.2f %.3f %s %s %d %s %d %d %s\n'%(sess,gsd,jsd,k,x[0x3D4] if r[:4] in('late','HIT') else 0,g,w,t,c if isinstance(c,str) else '%X'%c if 0<=c<0x7FE else 'before' if c<0 else 'after',r,tg+1,note,L.n,N7,L.line)); W.flush(); done+=1
        if r[:3]=='HIT' : open(out+'.hit%d'%done,'wb').write(bytes(e.bwram[:0x2000]))
        if r[:5]!='early': good.remove(tg)
if __name__=='__main__':
    a=sys.argv; main(a[1],a[2],int(a[3]),float(a[4]),float(a[5]),int(a[6]),maxs=float(a[7]) if len(a)>7 else 560)
