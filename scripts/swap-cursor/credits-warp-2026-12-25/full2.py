# credits route that only uses story-flag memory ($7089/$708A), from the card with buttons only; records the exact input list (dead ends removed). args: id, first wait, hold, gap
import nav, hop as H
from hop import *
from rx import Emu
ID,W0,HOLD,GAP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T=time.time()
LOG=[]; MARK={}
_s,_l,_v=Emu.step,Emu.load,Emu.save
def step(self,b="",n=1): LOG.append((b,n)); _s(self,b,n)
def save(self): return _v(self)+(list(LOG),)
def load(self,st):
    if len(st)>2: LOG[:]=st[2]
    _l(self,st[:2])
Emu.step,Emu.load,Emu.save=step,load,save
def P(e,b,n=2,w=8): e.step(b,HOLD); e.step('',w-8+GAP)
nav.P=P
A=0x3089; W=lambda:'%02X%02X'%(e.bwram[A+1],e.bwram[A])
def dsw(s1,s2,m):
    # nav.direct, with the place of the confirming A remembered
    if e.wram[0x929]==0: P(e,'R',2,10)
    n=0
    while e.wram[0x92A]!=s1-1 and n<260: P(e,'D'); n+=1
    P(e,'L',2,10); P(e,'A',2,12); P(e,'R',2,10); k=0
    while e.wram[0x92A]!=s2-3 and k<260: P(e,'D' if e.wram[0x92A]<s2-3 else 'U'); k+=1
    MARK[m]=len(LOG); P(e,'A',2,40); return n,k
WALK='L ULB URB URB URB URB URB URB U U L ULB U URB UR U U U U U UL URB URB ULB UL URB DL UL DL D URB'
def mines():
    for d in WALK.split():
        if 'B' in d: e.step(d,16); e.step(d[:-1],16); e.step('',14)
        else: e.step(d,20); e.step('',2)
        if e.room()!=0x6C: break
    e.step('',150); return e.room()==0x114
def tomap():
    s=e.save()
    for d in ('DL','D','L','DR','R'):
        e.step(d,60); e.step('',240)
        if e.wram[0xB]==0xC3: return True
        e.load(s)
    raise SystemExit('stuck')
e=emu('JP'); e.load(pickle.load(open(os.path.join(OUT,'card_JP.st'),'rb'))); LOG.clear(); i0=inv(e); e.step('',W0+1)
FILL=sys.argv[5] if len(sys.argv)>5 else ''
if FILL:   # junk in every byte that the junk test showed is not set by the game
    u=pickle.load(open(os.path.join(OUT,'unset.pkl'),'rb')); 
    for a in u: e.bwram[a]=int(FILL,16)
e.step('D',70); e.step('',120); s=e.save()
for w in (0,20,45,80,130):
    e.load(s); e.step('',w+1)
    if mines(): break
settle(e); r=e.room(); openswap(e); c=dsw(210,171,'t1'); closem(e); print(ID,'1: room %03X'%r,c,'T[38..3A]=%04X %04X %04X'%(tb(e,0x38),tb(e,0x39),tb(e,0x3A)),W(),round(time.time()-T),flush=True)
goto(e,496,272,4,200)
for d in ('D','DL','DR'):
    if e.room()!=0x114: break
    e.step(d,40); e.step('',150)
settle(e); goto(e,400,740,6,900)
if e.wram[0xB]!=0xC3: e.step('D',40); e.step('DL',30)
e.step('',240); print(' map %02X stop %d'%(e.wram[0xB],loc(e))); mapto(e,14,15); enter(e,40); print(' 2: room %03X'%e.room(),W(),round(time.time()-T),flush=True); tomap()
mapto(e,17,15); enter(e,40); r=e.room(); openswap(e); c=dsw(211,171,'t2'); closem(e); print(' 3: room %03X'%r,c,'T[38..3A]=%04X %04X %04X'%(tb(e,0x38),tb(e,0x39),tb(e,0x3A)),W(),round(time.time()-T),flush=True)
tomap(); mapto(e,14,15); enter(e,40); print(' 4: room %03X'%e.room(),W(),flush=True); tomap(); mapto(e,16,15); enter(e,40)
for i in range(6):
    goto(e,880,584,6,500); e.step('',60)
    if e.room()==0x4A: break
settle(e); e.step('',60); s=e.save()
for i in range(64):
    e.load(s); e.step('',i+1); openswap(e)
    if e.iram[0xCE]==0x8C: break
print(' 5: room %03X'%e.room(),'latched %02X'%e.iram[0xCE],'party',party(e),diff(i0,inv(e)) or 'bag same',round(time.time()-T),flush=True); c4=dsw(155,226,'warp'); closem(e); print(' after closing: room %03X'%e.room(),c4)
fr=sum(n for _,n in LOG); pr=sum(1 for b,n in LOG if b and n<=4)
pickle.dump((LOG,MARK),open(os.path.join(OUT,'full2_%s.pkl'%ID),'wb')); print(' input list',len(LOG),'steps',fr,'frames (%.1f min)'%(fr/60.1/60),'short presses',pr,round(time.time()-T))
