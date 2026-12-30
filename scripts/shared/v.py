"""v.py ROOM MODE ROUTE DIR [N] [run] : human-like test of one route, with a real save each time.
uneven holds, gaps or 1-3 frame overlaps between directions, random press moment. prints saved height, facing and camera"""
from cam import *
from s2 import camset,lim
import time
from collections import Counter,defaultdict
def saveto(e,t):
    """save into an empty slot (whichever the cursor reaches with Right, Down). returns the slot's bytes"""
    e.step('',110); pr(e,'R',4,34); pr(e,'D',4,34); old=[bytes(e.bwram[i*0x800:i*0x800+0x800]) for i in range(4)]
    e.step('A',3)
    for i in range(12):
        e.step('',10)
        for t in range(1,4):
            n=bytes(e.bwram[t*0x800:t*0x800+0x800])
            if n!=old[t]: e.step('',10); return bytes(e.bwram[t*0x800:t*0x800+0x800])
    return None
def human(e,room,route,rng,run=False,log=None):
    """returns False if something went wrong"""
    prev=''
    for c in route:
        d=c.upper()
        if prev:
            g=rng.choice([0,0,3,8,15])
            if g: e.step('',g)
            elif rng.random()<.6: e.step(prev+d if prev in 'UD' and d in 'LR' or prev in 'LR' and d in 'UD' else d,rng.randint(1,3))
        k=d+('Y' if run else '')
        if c.islower(): e.step(k,rng.randint(8,20))
        else:
            p=raw(e); same=0; need=rng.randint(6,45); ok=False
            for i in range(700):
                e.step(k,1); q=raw(e)
                if not okay(e,room): return False
                same=same+1 if q==p else 0; p=q
                if same>=need: ok=True; break
            if not ok: return False
        prev=d
        if log is not None: log.append(raw(e))
    return okay(e,room)
ZO={}
def boxz(e,room):
    """address of the save box's own height (bobs over 64 frames, 118/16 pixel)"""
    if room in ZO: return ZO[room]
    S=e.save(); T=[]
    for t in range(140): T.append(bytes(e.bwram[0x2000:0x3000])); e.step('',1)
    e.load(S); ZO[room]=None
    for o in range(0x40,0xFFE,2):
        v=[x[o]|x[o+1]<<8 for x in T]
        if max(v)-min(v)==118 and v[0:60]==v[64:124]: ZO[room]=(0x2000+o,max(v)); break
    return ZO[room]
def ontime(e,room,rng):
    """wait until the box starts to come down, then 60 to 74 frames more = 4 before to 10 after the next time it does"""
    a,hi=boxz(e,room); p=0
    for i in range(140):
        v=e.bwram[a]|e.bwram[a+1]<<8
        if v<hi and p==hi: break
        p=v; e.step('',1)
    return rng.randint(*[64+int(q) for q in os.environ.get('WINR','-4:10').split(':')])
def trial(e,room,route,d,rng,s0,run=False,near=True):
    e.load(s0); o=BX[room]
    if near:
        for _ in range(20):
            e.load(s0); ok=True
            for _ in range(rng.randint(1,4)):
                e.step(rng.choice(['U','D','L','R','UL','UR','DL','DR'])+('Y' if rng.random()<.3 else ''),rng.randint(6,45))
                if not okay(e,room): ok=False; break
            x,y,z=e.pos()
            if ok and abs(x-o['x'])<=110 and abs(y-o['y']-13)<=90 and abs(z-o['z'])<=2: break
        else: return ('nostart',)
    st=raw(e)
    if not human(e,room,route,rng,run): return ('lost',st)
    p=raw(e)
    if os.environ.get('WIN') and boxz(e,room): w=ontime(e,room,rng); h=rng.randint(2,12); e.step('',w-h); e.step(d,h)
    else: e.step('',rng.randint(0,64)); e.step(d,rng.randint(2,12))
    e.step(d+'B',rng.randint(3,9))
    for i in range(80):
        e.step(d,1)
        if e.room()!=room: return ('left',st)
        if mode(e)!=0xC0: break
    else: return ('miss',st,p,raw(e))
    if raw(e)[:2]!=(o['x']*16,(o['y']-3)*16): return ('otherbox',st,p,raw(e))
    q=saveto(e,3); 
    if q is None or q[0]==255: return ('nosave',st)
    return ('ok',st,p,q)
def drop(e,room,rng):
    """hit the box with Up held, leave the menu with B. Mario falls down right in front of the box"""
    e.step('',rng.randint(0,64)); 
    if jump(e,room,'U',rng,200,False) is None: return False
    e.step('',rng.randint(30,120))
    for i in range(5):
        e.step('B',rng.randint(3,8)); e.step('',50)
        if mode(e)==0xC0: break
    return settle(e) and e.room()==room
def work(a):
    room,md,route,d,n,run,seed=a; M=md[0]=='M'; md=(md[1:] or 'L'); rng=random.Random(seed); rng=random.Random(seed*7919+room); e=new(); f,src=base_save(room); R=[]; T=time.time()
    o=BX[room]
    while len(R)<n and time.time()-T<46:
        if md=='W':
            if not R: enter(e,f,room); s0=e.save()
            R.append(trial(e,room,route,d,rng,s0,run))
        elif md[0]=='D':
            # md = D:<holds to the door>:<direction back in>. leave and come back like a person, then the route
            if not R or M: enter(e,camset(f,*lim(o,o['x']-rng.randint(112,143)-rng.random(),o['y']+10-o['z']-rng.randint(109,124)-rng.random())) if M else f,room); s0=e.save()
            _,q,bk=md.split(':'); e.load(s0)
            if M:
                if not drop(e,room,rng): R.append(('nodrop',)); continue
            else: e.step(rng.choice('LRU'),rng.randint(1,12))
            e.step('',rng.randint(1,20))
            for c in q:
                for i in range(500):
                    e.step(c,1)
                    if e.room()!=room: break
                    if i>60 and c!=q[-1] and i%12==0:
                        z=raw(e); e.step(c,6)
                        if raw(e)==z: break
            if e.room()==room or not settle(e): R.append(('nodoor',)); continue
            e.step('',rng.randint(0,40)); 
            for i in range(300):
                e.step(bk,1)
                if e.room()==room: break
            e.step(bk if rng.random()<.5 else '',rng.randint(1,40))
            if e.room()!=room or not settle(e): R.append(('noback',)); continue
            s1=e.save(); R.append(trial(e,room,route,d,rng,s1,run,False))
        elif os.environ.get('START'):
            ld(e,os.environ['START'])
            if not drop(e,room,rng): R.append(('nodrop',)); continue
            R.append(trial(e,room,route,d,rng,e.save(),run,False))
        elif md=='L':
            cx,cy=lim(o,o['x']-rng.randint(112,143)-rng.random(),o['y']+10-o['z']-rng.randint(109,124)-rng.random()); g=bytearray(f); g[0x3CF]=rng.randint(0,7)
            if not enter(e,camset(g,cx,cy),room): R.append(('noload',)); continue
            s0=e.save()
            for _ in range(2):
                e.load(s0)
                if M and not drop(e,room,rng): R.append(('nodrop',)); continue
                R.append(trial(e,room,route,d,rng,e.save(),run,False))
    return R
def show(a,R):
    C=Counter(r[0] for r in R); G=defaultdict(Counter)
    for r in R:
        if r[0]=='ok': q=r[3]; G[q[0x3D4]|q[0x3D5]<<8][(q[0x3CF],)+tuple(round(sg(q[i]|q[i+1]<<8)/16,2) for i in (0x3D8,0x3E0))]+=1
    print('%03X %s %s +B(%s)%s : %s ; end spots %s'%(a[0],a[1],a[2],a[3],' RUN' if a[5] else '',dict(C),dict(Counter((r[2][0]/16,r[2][1]/16) for r in R if r[0]=='ok').most_common(4))))
    hs=sorted(G); base=BX[a[0]]['z']*16+(0xF45 if a[0]!=0xE3 else 0xF00)
    for nm,H in (('box lowest',[h for h in hs if h-base<=0x14]),('other heights',[h for h in hs if h-base>0x14])):
        c=Counter()
        for h in H: c.update(G[h])
        print('    %-14s'%nm,' | '.join('dir %d cam %g,%g: %d'%(k+(v,)) for k,v in c.most_common(6)))
    bad=[r for r in R if r[0]!='ok']
    if bad: print('    problems from',[(r[0],)+tuple(v/16 for v in r[1][:2]) for r in bad if len(r)>1][:3],[tuple(v/16 for v in r[2][:2])+tuple(v/16 for v in r[3][:3]) for r in bad if r[0] in ('miss','otherbox')][:3])
    sys.stdout.flush()
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for s in sys.argv[2:]:
        r,md,rt,d=s.split(',')[:4]; J.append((int(r,16),md,rt,d,int(sys.argv[1]),'run' in s,int(os.environ.get('SEED','1'))))
    with Pool(8) as p:
        for a,R in zip(J,p.imap(work,J)): pickle.dump((a,R),open(os.path.join(H,'out','v_%03X_%s_%s%s%s.pkl'%(a[0],a[1][:2].strip(':'),a[2].replace('u','_u').replace('d','_d').replace('l','_l').replace('r','_r'),a[3],('_run' if a[5] else '')+('_win' if os.environ.get('WIN') else ''))),'wb')); show(a,R)
