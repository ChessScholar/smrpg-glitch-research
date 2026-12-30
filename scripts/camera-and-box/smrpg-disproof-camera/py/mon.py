# Monstro Town: leave the small room (10B) with only Down+Left held, fall into the hole, save. Then load that file, hold Up, save again.
from cam import *
seed=int(sys.argv[1]); e=Q(os.path.join(H,'cards/031 Lands End Revisit.srm'),seed); e.reent=0; e.files(); e.loadf(1); e.r('',150); s0=e.save(); t0=time.time(); n=0
out=open(os.path.join(H,'out','monstro_%d.jsonl'%seed),'w')
def tomenu(d,mx=700):
    for i in range(mx):
        e.r(d)
        if e.mode()!=0xC0: 
            for k in range(300):
                if e.mode()==0xC3: return True
                e.r('')
    return False
def rec(b,**k): out.write(json.dumps(dict(k,n=n,h='%02X'%b[0x3d4],cam=b[0x3d8:0x3e8].hex(),room='%03X'%(b[0x3c0]|b[0x3c1]<<8),pre=b[0x3c8:0x3d8].hex()))+'\n'); out.flush()
while time.time()-t0<float(sys.argv[2]):
    n+=1; e.load(s0); e.rn=random.Random(seed*1000+n); rn=e.rn
    try:
        for _ in range(e.j(0,3)): e.r(rn.choice(['L','UL','D','DR','R']),e.j(5,60))
        run=rn.random()<.4; into=False
        for i in range(900):
            e.r('UR' if rn.random()<.9 else 'R')
            if e.room()==0x10B: into=True; break
            if e.mode()!=0xC0: break
        if not into: continue
        e.waitf(); e.r('',e.j(45,90))
        for _ in range(e.j(0,4)):          # walk about inside the small room
            for i in range(e.j(10,70)):
                e.r(rn.choice(['U','R','UR']) if i==0 else 'UR'[rn.random()<.5:][:1])
                if e.room()!=0x10B: raise Fail('left early')
        style=rn.choice(['held','repress','rolled']); y='Y' if run else ''
        for i in range(900):               # Down+Left until the door
            e.r('DL'+y)
            if e.room()!=0x10B: break
        else: raise Fail('stuck inside '+str(e.pos()))
        if style!='held': e.r('',e.j(5,45)); e.waitf()
        if style=='repress': e.r('',e.j(40,90))
        if style=='rolled': e.r('',e.j(40,90)); e.r(rn.choice('DL')+y,e.j(1,4))
        if not tomenu('DL'+y): raise Fail('no menu '+style+str(e.pos()))
        b=e.dosave(1); rec(b,ok=1,kind='door',style=style,run=run)
        if rn.random()<.5:                 # reset, load it, Up into the hole, save in slot 2
            e.reboot(); e.loadf(1); e.r('',e.j(100,170))
            if not tomenu('U'): raise Fail('no menu after load')
            b=e.dosave(2); rec(b,ok=1,kind='load+Up',style='',run=False)
    except Fail as x: out.write(json.dumps(dict(ok=0,n=n,why=str(x)))+'\n')
