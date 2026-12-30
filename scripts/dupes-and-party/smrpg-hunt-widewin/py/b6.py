# new guide steps: sloppy street walk, then into the small room, out with Down+Left held, save. is the file always the same? and is the second save of the NEW file needed?
from mk import *
import json,random,time,collections
seed,T=int(sys.argv[1]),float(sys.argv[2]); R=random.Random(seed); e=new(None); N=open('../out/U_N.bin','rb').read(); OR=open('../out/W_OR.bin','rb').read()
boot(e,[N]); loadslot(e); e.step('',300); play(e,json.load(open('../out/path_jump.json'))); e.step('',250); pb=json.load(open('../out/path_back.json')); play(e,pb[0]); e.step('',90); S0=e.save(); W=[]
for k,f in pb[1]: play(e,[(k,f)]); W.append(e.pos()[:2])
W=[w for w in W if w[0]<650]; first=collections.Counter(); again=collections.Counter(); t0=time.time(); n=0
while time.time()-t0<T:
    e.load(S0); e.step('',R.randint(0,60))
    for w in W:
        tx,ty=w[0]+R.randint(-12,12),w[1]+R.randint(-8,8); run=R.choice(['Y','Y',''])
        for i in range(300):
            if mode(e)!=0xC0 or e.iram[0x113]!=0xFF: break
            x,y,_=e.pos(); k=('R' if tx-x>3 else 'L' if tx-x<-3 else '')+('U' if ty-y<-3 else 'D' if ty-y>3 else '')
            if not k: break
            if R.random()<.03: k+='B'
            e.step(k+run,R.randint(1,5))
    if e.room()!=0x144 or mode(e)!=0xC0 or not nav(e,0x10B,(790,672),maxn=700): print('walk failed',e.pos()); continue
    e.step('',200); p=nav(e,0x144,None,maxn=600,jump=False); e.step('',R.randint(0,30))
    for i in range(500):
        if mode(e)==0xC3: break
        e.step('DL',1)
    e.step('',150); S=saveto(e,3); first[S]+=1
    def ag(S):
        boot(e,[S]); loadslot(e); e.step('',180+R.randint(0,90))
        for i in range(700):
            if mode(e)==0xC3: break
            e.step('U',1)
        e.step('',150); return saveto(e,3)
    a=ag(S); b=ag(a); again[(a==b,str([(x,c) for x,c in wins(a,OR) if c>3]))]+=1; n+=1
print('runs',n,'| kinds of first save',len(first),'| (written on the try is the same with or without the extra save, good stretch against the old file):',dict(again))
