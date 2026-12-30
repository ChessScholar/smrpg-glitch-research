# One full run from power-on. Card: slot 1 = Swap file made earlier by a real Reset (3 members, Bowser never joined), slot 2 = preset 031.
# Buttons and one real mid-frame Reset only. No memory edits, no save states. usage: full.py SEED N
import sys,random,time
from cut import *
from route import src
exec(src('walk.py',['goto'])); V={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0),'UL':(-1,-.5),'UR':(1,-.5),'DL':(-1,.5),'DR':(1,.5)}
exec(src('chain.py',['openswap','cur','sw','closem'])); exec(src('nav.py',['direct','leaveinn'])); P_=lambda e,b,n=2,w=8:(e.step(b,n),e.step('',w)); P=P_
sd,N0=int(sys.argv[1]),int(sys.argv[2]); rr=random.Random(sd); R=lambda a,b: rr.randint(a,b); W=open('../out/full_%d.txt'%sd,'w')
def say(*a): print(sd,*a,flush=True); print(*a,file=W,flush=True)
G=0x1F800; NM=['Mario','Peach','Bowser','Geno','Mallow']
gear=lambda e:{n:bytes(e.wram[G+20*k+12:G+20*k+15]).hex() for k,n in enumerate(NM)}
party=lambda e:[NM[x] if x<5 else x for x in e.iram[0x33:0x33+e.iram[0x32]]]
def swap142(e):
    openswap(e); r=direct(e,142,0); closem(e); return r[:2]
T=time.time(); e=new(); rows_=[]; _st=e.step
def rec(b='',n=1): rows_.append((b,n)); _st(b,n)
e.step=rec
O=step1(e,R); say('threw away 12 items and saved, sum',bagsum(O)); step2(e,R); goslot(e,0); say('gear before the cut save',gear(e),'coins',e.u16(e.wram,G+0xAF)); N=None
pr(e,'A',2,40); pr(e,'U',2,40); h,a=arm(e); e.step('A',1); a.value=N0; rows_.append(('RESET after %d instructions of this frame'%N0,1)); _st('',1); a.value=BIG
s=slot(e,0); say('Reset at instruction',N0,'slot is a mix:',s!=O,'loads:',(sum(s[:0x7FC])+s[0x7FC]+256*s[0x7FD])&0xFFFF==0xFFFF)
e.lib.retro_reset(); e.step('',400)
for i in range(6): pr(e,'S',2,60)
png(e,'f%d_a'%sd); loadslot(e,0); e.step('',300+R(0,40)); say('loaded',inf(e)[:90],party(e),gear(e),'Swap',bool(e.bwram[0x3062]&4))
leaveinn(e); e.step('A',3); e.step('',360); say('room %03X'%e.room(),'mode %02X'%mode(e)); say('swap 1 presses',swap142(e),party(e),gear(e))
e.step('DL',90); e.step('',200+R(0,30)); say('world map' if mode(e)==0xC3 else 'NOT on the map'); e.step('A',3); e.step('',360); say('room %03X'%e.room())
say('swap 2 presses',swap142(e),party(e),gear(e)); ok=e.wram[G+40+14]==0x51
openswap(e); c=[(x,e.wram[0xFA81+128*x]) for x in range(3,250) if e.iram[0x33+x]==2]; say('spots holding a 2',c); say('swap 3 Downs',sw(e,216)); closem(e); say(party(e),gear(e))
pr(e,'X',2,110); png(e,'f%d_b'%sd)
for _ in range(3): pr(e,'D',2,20)
pr(e,'A',2,110); png(e,'f%d_c'%sd); 
for _ in range(4):
    if mode(e)==0xC0: break
    pr(e,'B',2,90)
say('after opening Equip and closing it',gear(e)); say('RESULT','BOWSER WEARS THE SCARF' if ok and e.wram[G+54]==0x51 and 'Bowser' in party(e) else 'no','frames',sum(n for _,n in rows_),round(time.time()-T),'s')
pickle.dump(rows_,open('../out/rows_%d.pkl'%sd,'wb'))
pickle.dump(e.save(),open('../st/end_%d'%sd,'wb'))
