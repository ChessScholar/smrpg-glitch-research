# step 4: random buttons from the free arrival point. Alarm: room 232, no script running, cell outside the 4 arrival + 2 trigger cells (and not (16,37)), or a party change. args: tag slot seconds seed
from common import *
t,slot,sec,seed=sys.argv[1],*map(int,sys.argv[2:5]); rnd=random.Random(seed); e=start(t,slot); base=free232(e,t); ck=Clock(sec); party=bytes(e.iram[0x32:0x38])
eps=menus=nofire=worst=after=0; ev=collections.Counter(); odd=[]; zmax=0; spots=set(); f0=e.frame; n0=0
while ck.ok():
    e.load(base); eps+=1; hist=[]; run=0; post=0; keep=rnd.random()<.2; stop=False
    for _ in range(60):
        if rnd.random()<.12: b,n=rnd.choice('XXSEA'),rnd.randint(1,4)
        else: b=rnd.choice(('U','U','UL','UL','UR','UR','L','R','D',''))+rnd.choice(('','Y','Y'))+('B' if rnd.random()<.4 else ''); n=rnd.randint(1,14)
        hist.append((b,n))
        for _ in range(n):
            e.step(b,1); n0+=1; k,v=look(e)
            if k=='menu': menus+=1; continue
            if k=='event':
                if not post: ev[v]+=1
                post+=1; after+=1; run=0
                if not keep or post>80: stop=True; break
                continue
            if k=='room': stop=True; break
            q=e.pos(); zmax=max(zmax,q[2]); spots.add(q[:2]); run=run+1 if k=='trig' and q[1]<310 and q[0]<=512 else 0; worst=max(worst,run)
            if (k=='OUT' and v!=(16,37)) or bytes(e.iram[0x32:0x38])!=party or post and k in('ok','trig'): odd.append((k,v,q,'after event' if post else '',list(hist))); stop=True; break
        if stop: break
kinds=collections.Counter((o[0],o[3]) for o in odd)
print(t,'fuzz seed',seed,'%.0fs'%(time.time()-ck.t0),'tries',eps,'frames',n0,'events',dict(ev),'menu frames',menus,'frames played on after an event',after,'zmax',zmax,'free spots',len(spots),'y min',min(s[1] for s in spots),'ALARMS',len(odd),dict(kinds)); [print('   ',str(o)[:400]) for o in odd[:3]]
pickle.dump(odd,open(os.path.join(OUT,'fuzz_%s_%d.pkl'%(t,seed)),'wb'))
