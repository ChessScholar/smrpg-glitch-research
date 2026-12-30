# No edits: random buttons in the pause menu (all submenus) from early saves. Does anything change the main list 091C-0924 or count 091B, push the cursor past the count, or put 7 under it?
import sys, random, time
from lab import *
t=sys.argv[1]; e=emu(t); T=time.time(); rnd=random.Random(int(sys.argv[2])); fr=0; bad=[]; runs=0; cur=set(); sv=[0,2,5,8,11]
sizes={}
while time.time()-T<45:
    n=sv[runs%5]; e.load(state(t,n)); sizes[n]=e.iram[0x32]; runs+=1
    e.step('X',2); e.step('',90)
    if e.wram[0xB]!=0xC3: continue
    base=bytes(e.wram[0x91B:0x925])
    for _ in range(250):
        b=rnd.choice('AAAABBUDDLRXYSlr'); k=rnd.randint(1,3); g=rnd.randint(0,20); e.step(b,k); e.step('',g); fr+=k+g
        if e.wram[0xB]!=0xC3: break
        now=bytes(e.wram[0x91B:0x925]); c=e.wram[0x928]; cur.add(c)
        if now!=base or c>=base[0] or (c<9 and now[1+c]==7): bad.append((n,runs,now.hex(),c)); base=now
        if e.wram[0x926]: pass
print(t,'runs',runs,'frames',fr,'party sizes',sizes,'cursor values seen',sorted(cur),'list/count/cursor problems',len(bad),bad[:4])
