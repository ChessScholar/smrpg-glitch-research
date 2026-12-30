"""first save at Mario's Pad with everyday walking (no exact spots), Up held + B mashed at the block; then load, Up + mash, save. which walks always give camera 48,164?"""
import sys; WHO,SD,WAY=sys.argv[1],int(sys.argv[2]),sys.argv[3]; sys.argv=['x','1','1','LUL']
src=open('j4.py').read(); exec(src[src.index('from cam3h'):src.index('C={}')])
random.seed(SD*31+len(WAY)); ri=random.randint; C=Counter(); H=Counter(); mis=Counter(); keep=[]; bad=[]
def left_until_stop():
    e.step('L',ri(90,200)); return e.pos()
def old():
    last=None; n=0
    for f in range(260):
        e.step('L'); x=e.pos()[0]
        n=n+1 if x==last else 0; last=x
        if n>12: break
    e.step('L',ri(5,50)); return e.pos()
while time.time()-T0<48:
    e.load(s); e.step('',ri(0,30)); e.step('U',ri(75,110)); q=left_until_stop(); e.step('',ri(5,30))
    if WAY=='down': e.step('D',ri(12,35)); e.step('',ri(3,20))
    if WAY=='downright': e.step('DR',ri(10,20)); e.step('',ri(3,20))
    tx=160+ri(-8,8)
    for k in range(120):
        if e.pos()[0]>=tx: break
        e.step('R')
    e.step('',ri(5,30)); p=e.pos()
    ok=False
    for _ in range(5):
        p=e.pos(); ok=hop('U',ri(3,10))
        if ok: break
        e.step('',ri(10,40)); e.step('D',ri(8,25)); e.step('',ri(5,30)); tx=160+ri(-8,8)
        for k in range(60):
            x=e.pos()[0]
            if abs(x-tx)<=1: break
            e.step('R' if x<tx else 'L')
    if not ok: mis['no menu, at %s'%(p[:2],)]+=1; continue
    e.step('U',60); d=saveto(3); m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2)
    if mash(first=ri(0,120)) is None: mis['mash no menu']+=1; continue
    e.step('U',60); d2=saveto(3); keep.append((WAY,q,p,d,d2)); C[fc(d2)]+=1; H['%02X'%d2[0x3D4]]+=1
    if fc(d2)!=(48,164): bad.append((q[:2],p[:2],fc(d)))
pickle.dump(keep,open('../out/j5_%s%d%s.pkl'%(WHO,SD,WAY),'wb')); print(WHO,WAY,'cameras',dict(C),'heights',dict(H),'misses',dict(mis),'bad',bad[:5])
