# batch.py name start slot steps jump seed secs [flags]  : one worker, repeats the written steps and logs each save as one JSON per trial
from cam import *
name,start,slot,steps,jump,seed,secs=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4].split(','),sys.argv[5],int(sys.argv[6]),float(sys.argv[7]); fl=sys.argv[8] if len(sys.argv)>8 else ''
win=(-4,10)
for f in fl.split('/'):
    if f.startswith('win'): win=tuple(int(v) for v in f[3:].split(':'))
nowander='nowander' in fl
if start.endswith('.st'):
    e=Q(None,seed); e.get(start); e.reent=0
else:
    e=Q(os.path.join(H,start),seed); e.reent=0; e.files(); e.loadf(slot); e.r('',30)
e.findbox(); s0=e.save(); room=e.room(); t0=time.time(); out=open(os.path.join(H,'out','%s_%d.jsonl'%(name,seed)),'w'); n=0
while time.time()-t0<secs:
    n+=1; rn=random.Random(seed*100000+n); e.load(s0); e.rn=rn; e.reent=0
    style=rn.choice(['gap','gap','fast','roll']); early=rn.random()<.5; air=rn.random()<.15
    try:
        for t in range(6 if 'far' not in fl else 3):          # vary the way in; a wander that ends in a fight or on the map is thrown away
            try:
                e.load(s0); e.r('',e.j(0,63))
                if not nowander: e.wander(e.j(8,20) if 'far' in fl else e.j(0,6))
                e.findbox(); e.tobox(); e.leave(); break
            except Fail as x: why=str(x)
        else: raise Fail('setup: '+why)
        for rep in range(2):        # two saves in a row without loading
            res=dict(name=name,seed=seed,n=n,rep=rep,style=style,early=early,air=air,reent=e.reent,start=[v/16 for v in e.xy()])
            try:
                if not air:
                    q=0; lz=None
                    for i in range(200):
                        z=e.z(); q=q+1 if z==lz else 0; lz=z
                        if q>=3: break
                        e.r('')
                    e.r('',e.j(0,40))
                e.findbox() if not air else None
                res['land']=[v/16 for v in e.xy()]
                e.routine(steps,jump,style,win,early); b=e.dosave(rep+1)
                res.update(ok=1,room='%03X'%(b[0x3c0]|b[0x3c1]<<8),w=e.w,h='%02X'%b[0x3d4],cam=b[0x3d8:0x3e8].hex(),pre=b[0x3c8:0x3d8].hex(),x=int.from_bytes(b[0x3d8:0x3da],'little',signed=True)/16,y=int.from_bytes(b[0x3e0:0x3e2],'little',signed=True)/16,tr=[(t[0],t[1]/16,t[2]/16) for t in e.trace],jx=[v/16 for v in e.jx])
                out.write(json.dumps(res)+'\n'); out.flush()
                e.leave()
            except Fail as x: res.update(ok=0,why=str(x),tr=[(t[0],t[1]/16,t[2]/16) for t in getattr(e,'trace',[])]); out.write(json.dumps(res)+'\n'); break
            except StopIteration: res.update(ok=0,why='box stopped (menu opened during the walk)'); out.write(json.dumps(res)+'\n'); break
    except Fail as x: out.write(json.dumps(dict(name=name,seed=seed,n=n,ok=-1,why=str(x)))+'\n')
    out.flush()
