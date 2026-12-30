# out of the small room with Down+Left held early (during the black screen) until the save menu opens. kinds: map = after the world map trip, room = only in and out of the small room
from mk import *
import json,random,time,collections
kind,seed,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); R=random.Random(seed); N=open('../out/U_N.bin','rb').read(); e=new(None)
if kind=='map': ld(e,'b_in')
else: boot(e,[N]); loadslot(e); e.step('',300); play(e,json.load(open('../out/ex_10B_C0.json'))); e.step('',200)
P=nav(e,0x144,None,maxn=1200,jump=False)   # nav leaves the emulator just after the last step
print(kind,'at the door',e.pos(),hex(e.room())); S0=e.save()
# when can Mario move?
n0=0
while n0<200 and not controllable(e): e.step('',1); n0+=1
print('  can move after',n0,'frames')
skip=set(range(0x64,0xB1)); d2=lambda a,b: tuple((i,b[i]) for i in range(0x7FC) if a[i]!=b[i] and i not in skip)
f=lambda d:' '.join('%X:%02X'%x for x in d)[:150] or 'same as the guide save'
for run in ('Y',''):
  for early in (True,False):
    A=collections.Counter(); C=collections.Counter(); n=fail=0; t0=time.time()
    while time.time()-t0<T/4:
        e.load(S0); w=R.randint(0,max(1,n0-6)) if early else n0+R.randint(0,40); e.step('',w)
        for i in range(500):
            if mode(e)==0xC3: break
            e.step('DL'+run if mode(e)==0xC0 and e.iram[0x113]==0xFF else 'DL',1)
        if mode(e)!=0xC3: fail+=1; continue
        e.step('',150); S=saveto(e,3); A[d2(N,S)]+=1; n+=1
        if n%3==1:
            boot(e,[S]); loadslot(e); e.step('',180+R.randint(0,60))
            for i in range(700):
                e.step('U',1)
                if mode(e)==0xC3: break
            e.step('',150); C[d2(N,saveto(e,3))]+=1
    print(kind,'run' if run else 'walk','held early' if early else 'pressed late','| saves',n,'no menu',fail,'| kinds',len(A),'then',len(C)); [print('   ',v,f(k)) for k,v in A.most_common(3)]; [print('    again',v,f(k)) for k,v in C.most_common(2)]
