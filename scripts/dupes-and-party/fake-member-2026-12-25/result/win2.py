# BUTTONS ONLY: same fight, random press rhythm; give up early once the last-slot Mario drops under 15 HP; want a win with a safe HP value
from fm import *
import json, random
t,seed,s0=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=time.time(); e=emu(t); sv=pickle.load(open(os.path.join(OUT,'fight_%s_%s.st'%(t,seed)),'rb')); tries=0
hp3=lambda:e.wram[0xFA80+0x111]|e.wram[0xFA80+0x112]<<8
for s in range(s0,s0+400):
    if time.time()-T>46: break
    r=random.Random(s); e.load(sv); v0=inv(e); n=0; log=[]; paid=None; tries+=1; ok=0
    while n<12000 and time.time()-T<56:
        k=('A' if r.random()<.8 else r.choice('LRUD')) if paid else 'A'; g=r.randint(6,30); e.step(k,2); e.step('',g); log.append((k,2,g)); n+=2+g; v=inv(e)
        if paid is None:
            if v[0x0B]!=v0[0x0B]: paid=(n,v[1]); 
            elif hp3()<15: break
        if paid and n>paid[0]+4500: break
        if e.wram[0xB]==0xC0 and controllable(e): ok=1; break
    if paid:
        v=inv(e); print(t,'fight',seed,'rhythm',s,'paid at',paid[0],'HP then',paid[1],'BACK IN FIELD' if ok else 'stuck','frames',n,'party',party(e),'level %d EXP %d HP %d/%d atk %d def %d'%(v[0],v[10]|v[11]<<8,v[1]|v[2]<<8,v[3]|v[4]<<8,v[6],v[7]),'| changed',diff(v0,v)[:330],flush=True)
        if ok: pickle.dump(e.save(),open(os.path.join(OUT,'won_%s_%s.st'%(t,seed)),'wb')); json.dump(log,open(os.path.join(OUT,'won_%s_%s.json'%(t,seed)),'w')); shot(e,os.path.join(OUT,'won_%s_%s.png'%(t,seed))); break
print(t,seed,'tries',tries,round(time.time()-T),'s')
