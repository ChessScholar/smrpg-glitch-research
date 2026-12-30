"""simpler inn version: load, hold Left until he stops, small walk back, jump, save, load, jump, save. how often is the camera the same?"""
import sys; WHO,SD=sys.argv[1],int(sys.argv[2]); sys.argv=['x','1','1','LUL']
from cam3h import *
import random,time
from collections import Counter
random.seed(SD*31+9); T0=time.time(); b=open('../out/card_sloppy1.bin','rb').read(); P=b[0:0x7FE] if WHO=='O' else b[0x800:0xFFE]; sg=lambda v:v-65536 if v>32767 else v; fc=lambda q:(sg(q[0x3D8]|q[0x3D9]<<8)/16,sg(q[0x3E0]|q[0x3E1]<<8)/16)
def lod(P,b,n):
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step(b,n)
lod(P,'',300); s=e.save(); C1=Counter(); C2=Counter(); mis=Counter()
while time.time()-T0<42:
    e.load(s); e.step('',random.randint(0,40)); e.step('L',random.randint(60,120)); e.step('',random.randint(0,15)); w=e.pos()[:2]; ok=False
    for _ in range(4):
        tx,ty=48+random.randint(-9,9),random.randint(117,128)
        for k in range(90):
            x,y,z=e.pos()
            if abs(x-tx)<=1 and abs(y-ty)<=1: break
            e.step(('L' if x>tx+1 else 'R' if x<tx-1 else '')+('U' if y>ty+1 else 'D' if y<ty-1 else ''))
        e.step('',random.randint(5,60))
        if e.room()!=0x151: break
        ok=hop('U')
        if ok: break
        e.step('',30)
    if not ok: mis['no hit or left']+=1; continue
    d=saveto(3); C1[fc(d)]+=1; lod(d,'U',random.randint(240,246)); 
    if hop('U'): q=saveto(3); C2[fc(q)]+=1
print(WHO,SD,'left stop',w,dict(mis),'\n first',C1.most_common(6),'\n second',C2.most_common(8))
