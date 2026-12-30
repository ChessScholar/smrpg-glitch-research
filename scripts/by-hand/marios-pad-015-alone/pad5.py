"""Mario's Pad: walk from the entrance to somewhere around the block, jump with Up held, save (first save), then power on, load, timed jump, save (second save). usage pad2.py O|N seed"""
import sys; WHO,SD=sys.argv[1],int(sys.argv[2]); sys.argv=['x','1','1','LUL']
from cam3h import *
import random,time
from collections import Counter
random.seed(SD*13+5+2000); T0=time.time(); e.load(pickle.load(open('../out/pad_%s.st'%WHO,'rb'))); s=e.save(); sg=lambda v:v-65536 if v>32767 else v; cam=lambda:(sg(e.u16(e.bwram,0x2120))/16,sg(e.u16(e.bwram,0x2122))/16)
fc=lambda q:(sg(q[0x3D8]|q[0x3D9]<<8)/16,sg(q[0x3E0]|q[0x3E1]<<8)/16); C1=Counter(); C2=Counter(); keep=[]; miss=Counter()
def reload(d,w):
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2)
    for f in range(400):
        e.step('U'); 
        if e.room() and e.wram[0xB]==0xC0 and f>80 and e.pos()[2]==0: break
    e.step('U',w); return saveto(3) if hop('U') else None
C0=Counter()
def walk(tx,ty):
    for k in range(260):
        x,y,z=e.pos()
        if abs(x-tx)<=1 and abs(y-ty)<=1: return
        e.step(('L' if x>tx+1 else 'R' if x<tx-1 else '')+('U' if y>ty+1 else 'D' if y<ty-1 else ''))
while time.time()-T0<44:
    e.load(s); e.step('',random.randint(0,30)); walk(150+random.randint(-6,10),random.randint(279,288)); e.step('',random.randint(0,10)); e.step('L',random.randint(40,90)); px=e.pos()[0]; C0[cam()[0]]+=1
    if e.room()!=16: miss['left room']+=1; continue
    ok=False
    for _ in range(5):                      # line up somewhere below the block, jump up at it
        tx,ty=160+random.randint(-9,9),random.randint(286,303)
        for k in range(110):
            x,y,z=e.pos()
            if abs(x-tx)<=1 and abs(y-ty)<=1: break
            e.step(('L' if x>tx+1 else 'R' if x<tx-1 else '')+('U' if y>ty+1 else 'D' if y<ty-1 else ''))
        e.step('',random.randint(5,60)); p=e.pos(); c0=cam(); ok=hop('U')
        if ok: break
        e.step('',30)
    if not ok: miss['no hit']+=1; continue
    d=saveto(3); C1[fc(d)]+=1; d2=reload(d,max(1,round(7+random.gauss(0,2))))
    if d2: C2[(fc(d2),'%02X'%d2[0x3D4],d2[0x3C8:0x3D4].hex())]+=1; keep.append((d,d2,p,c0))
    else: miss['reload miss']+=1
pickle.dump(keep,open('../out/pad5_%s%d.pkl'%(WHO,SD),'wb')); print(WHO,SD,'camera x at the trees',dict(C0),'misses',dict(miss)); print(' first',C1.most_common(12)); [print(' second',k,n) for k,n in C2.most_common(8)]; print([(k[2],k[3],fc(k[0])) for k in keep][:8])
