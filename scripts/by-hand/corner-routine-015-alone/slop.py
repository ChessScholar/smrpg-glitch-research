"""O or N file -> out of the inn and in, short Up, Left, Up, Left, Up, hop while the block is low, save -> power on, load, Up held, tap B -> save"""
import sys,random,time
AV=sys.argv[1:]; sys.argv=['x','1','1','LUL']
from cam3h import *
who,seed=AV[0],int(AV[1]); random.seed(seed); T=time.time(); R=lambda a,b:random.randint(a,b); card=CARD
b=open('../out/card_sloppy1.bin','rb').read(); P={'O':b[0:0x7FE],'N':b[0x800:0xFFE]}[who]
def lod(P,b='',n=245):
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=card[0x7FF]; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step(b,n)
lod(P); b0=e.save(); out=[]; stat=Counter()
def dump(): return
while time.time()-T<38:
    e.load(b0); e.step('',R(0,20)); e.step('D',70); e.step('',R(120,150))
    for k in range(200):
        e.step('U')
        if e.room()==0x151: break
    e.step('',R(130,170))
    if e.room()!=0x151: stat['door']+=1; continue
    SL=seed%2==0
    e.step('U',R(6,17)); e.step('',R(0,15)); last='U'
    for ch in 'LULU':
        if SL: e.step('UL',R(0,5))            # thumb rolls over the diagonal
        e.step(ch,R(70,120)); e.step('',R(0,15) if not SL else R(0,1)*R(0,15))
    p=e.pos()[:2]
    if p!=(32,104): stat['stuck',p]+=1; continue
    b1=e.save()
    for _ in range(5):          # a person hops when the block looks low; the script tries until the height is low
        e.load(b1); e.step('',R(0,63))
        if not hop('U'): continue
        if e.u16(e.bwram,0x2004)&0xFF<0x5A: break
    else: stat['nolow']+=1; continue
    d=saveto(3); fin=[]
    for _ in range(1):
        lod(d,'U',R(239,246)); 
        if hop('U'): fin.append(saveto(3))
    out.append((d,fin))
pickle.dump(out,open('../out/slop_%s%d.pkl'%(who,seed),'wb'))
f=lambda q:'%02X %s%s %02X'%(q[0x3D4],q[0x3D8:0x3DA].hex(),q[0x3E0:0x3E2].hex(),q[0x40A])
print(who,seed,dict(stat)); [print('  ',f(d),'->',[f(x) for x in fin]) for d,fin in out]
