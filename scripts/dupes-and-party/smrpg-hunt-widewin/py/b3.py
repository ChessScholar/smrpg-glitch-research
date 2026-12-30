# a careful player. map: hold Down+Left from the door straight into the hole (first frames of the press a bit uneven, run or walk). street: clean walk along the street
from mk import *
import json,random,time,collections
kind,seed,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); R=random.Random(seed); N=open('../out/U_N.bin','rb').read(); e=new(None)
if kind=='map': ld(e,'b_144'); S0=e.save()
else:
    boot(e,[N]); loadslot(e); e.step('',300); play(e,json.load(open('../out/path_jump.json')))
    if e.room()!=0x18D: assert nav(e,0x18D,(336,456))
    e.step('',250); play(e,json.load(open('../out/path_back.json'))[0]); e.step('',90); S0=e.save()
    W=[(347,540),(443,590),(539,638),(635,686),(690,700),(720,712)]
skip=set(range(0x64,0xB1)); d2=lambda a,b: tuple((i,b[i]) for i in range(0x7FC) if a[i]!=b[i] and i not in skip)
A=collections.Counter(); C=collections.Counter(); D={}; n=fail=0; t0=time.time()
while time.time()-t0<T:
    e.load(S0); e.step('',R.randint(0,60)); run=R.choice(['Y','']); 
    if kind=='map':
        f=R.randint(0,6); e.step(R.choice('DL')+run,f) if f else None
        for i in range(400):
            if mode(e)!=0xC0 or e.iram[0x113]!=0xFF: break
            e.step('DL'+run,1)
    else:
        for j,w in enumerate(W):
            tx,ty=(w[0]+R.randint(-4,4),w[1]+R.randint(-3,3)) if j<len(W)-1 else w
            for i in range(600):
                if mode(e)!=0xC0 or e.iram[0x113]!=0xFF: break
                x,y,_=e.pos(); dx,dy=tx-x,ty-y; k=('R' if dx>3 else 'L' if dx<-3 else '')+('U' if dy<-3 else 'D' if dy>3 else '')
                if not k: break
                e.step(k+run,1)
    for i in range(400):
        if mode(e)==0xC3: break
        e.step('',1)
    if mode(e)!=0xC3: fail+=1; print('no menu at',e.pos()) if fail<4 else None; continue
    e.step('',150); S=saveto(e,3); A[d2(N,S)]+=1; D[bytes(S)]=1
    boot(e,[S]); loadslot(e); e.step('',180+R.randint(0,60))
    for i in range(700):
        e.step('U',1)
        if mode(e)==0xC3: break
    e.step('',150); C[d2(N,saveto(e,3))]+=1; n+=1
f=lambda d:' '.join('%X:%02X'%x for x in d)[:150] or 'same as the guide save'
p=lambda c:sum(v*(v-1) for v in c.values())/max(1,n*(n-1))
print(kind,'runs',n,'no menu',fail,'| two saves alike: first save %.2f, after load + Up %.2f'%(p(A),p(C)))
[print('  first',v,f(k)) for k,v in A.most_common(4)]; [print('  again',v,f(k)) for k,v in C.most_common(5)]
