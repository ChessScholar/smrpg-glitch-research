"""load the file with Up held, look at the X menu, close it, wait for the block's top, B as it comes down, save. same height/camera as the direct jump?"""
import sys; who,seed=sys.argv[1],int(sys.argv[2]); sys.argv=['x','1','1','LUL']
from cam3h import *
import random,time
from collections import Counter
random.seed(seed); T0=time.time(); b=open('../out/card_ON.bin','rb').read(); P={'O':b[0:0x7FE],'N':b[0x800:0xFFE]}[who]; C=Counter()
bh=lambda:e.u16(e.bwram,0x2364) if BH else 0
BH=1
def lod():
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step(random.choice(['U','']),random.randint(245,330))
lod(); base=[]; 
while time.time()-T0<40:
    if random.random()<.15: lod()
    s=e.save(); press(e,'X',2,random.randint(60,140)); m0=e.wram[0xB]
    for _ in range(4):
        press(e,'B',2,70)
        if e.wram[0xB]==0xC0: break
    e.step('U',random.randint(10,80)); k=0
    while bh()!=187 and k<200: e.step('U'); k+=1
    while bh()>=186 and k<300: e.step('U'); k+=1
    w=max(0,round(3+random.gauss(0,2))); e.step('U',w)
    if hop('U'): d=saveto(3); C[(d[0x3D4],d[0x3D8:0x3DA].hex(),d[0x3E0:0x3E2].hex(),d[0x3F0:0x443]==P[0x3F0:0x443],sum(d[:0x3C7])==sum(P[:0x3C7]))]+=1
    else: C['no hit']+=1
    e.load(s)
print(who,'menu mode %02X'%m0); [print('  h %02X cam %s %s flags same %s stats same %s'%k if k!='no hit' else k,n) for k,n in sorted(C.items(),key=str)]
