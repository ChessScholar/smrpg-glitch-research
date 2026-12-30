# sweep.py name start slot steps jump : one clean walk, then the jump at every frame -14..24 around the first frame of coming down
from cam import *
name,start,slot,steps,jump=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4].split(','),sys.argv[5]
lo,hi=(int(v) for v in (sys.argv[6] if len(sys.argv)>6 else '-14:20').split(':'))
if start.endswith('.st'): e=Q(None,7); e.get(start); e.reent=0
else: e=Q(os.path.join(H,start),7); e.reent=0; e.files(); e.loadf(slot); e.r('',30)
e.findbox(); s0=e.save(); prev=''
for t in range(12):
    e.load(s0); e.rn=random.Random(t)
    try: e.tobox(); e.leave(); break
    except Fail as x: pass
else: e.load(s0); print(name,'started from the loaded spot',e.pos())
e.r('',60)
for st in steps:
    if st[0]=='o': e.out(st[1]); e.r('',70)
    elif st[0]=='t': e.r(st[1],6); e.r('',10)
    else: e.hold(st,12); e.r('',5)
e.findbox(); s=e.save(); pos=e.xy(); o=[]
for early in ((True,) if jump==steps[-1] else (True,False)):
    row=[]
    for w in range(lo,hi+1):
        e.load(s); e.rn=random.Random(w+500)
        try: e.routine([],jump,'gap',(w,w),early); b=e.dosave(); row.append((w,b[0x3d4],b[0x3d8:0x3e8].hex(),int.from_bytes(b[0x3d8:0x3da],'little',signed=True)/16,int.from_bytes(b[0x3e0:0x3e2],'little',signed=True)/16))
        except Fail as x: row.append((w,0,'fail '+str(x)[:20],0,0))
        except StopIteration: row.append((w,0,'fail menu opened early',0,0))
    g=[]
    for r in row:
        if g and g[-1][2]==r[2]: g[-1][1]=r[0]; g[-1][4].append('%02X'%r[1])
        else: g.append([r[0],r[0],r[2],r[3:],['%02X'%r[1]]])
    print(name,'hold first' if early else 'press both together',' | '.join('%d..%d %s %s %s'%(a,b,c if c.startswith('fail') else '',xy,'' if c.startswith('fail') else ' '.join(h)) for a,b,c,xy,h in g))
