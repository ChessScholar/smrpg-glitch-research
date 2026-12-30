"""Mario's Pad: sloppy first save (three ways of walking up), then load with Up held and B mashed at a human rate, save. what differs between second saves in 3C0-443?"""
import sys; WHO,SD=sys.argv[1],int(sys.argv[2]); sys.argv=['x','1','1','LUL']
from cam3h import *
import random,time,pickle
from collections import Counter
random.seed(SD*7+(WHO=='N')); T0=time.time(); B='../../smrpg-hunt-byhand/out/pad_%s.st'%WHO; e.load(pickle.load(open(B,'rb'))); s=e.save(); z=lambda:e.u16(e.bwram,0x2004)
sg=lambda v:v-65536 if v>32767 else v; fc=lambda q:(sg(q[0x3D8]|q[0x3D9]<<8)/16,sg(q[0x3E0]|q[0x3E1]<<8)/16)
def to(tx,ty,n=260):
    for k in range(n):
        x,y,_=e.pos()
        if abs(x-tx)<=1 and abs(y-ty)<=1: return
        e.step(('L' if x>tx+1 else 'R' if x<tx-1 else '')+('U' if y>ty+1 else 'D' if y<ty-1 else ''))
def mash(lim=420,first=0):
    """Up held, B tapped by a person: period 5.5-9 frames, some wobble; stops when the save menu opens"""
    per=random.uniform(5.5,9); t=random.uniform(first,first+per); f=0; on=0
    while f<lim:
        if f>=t: on=3; t+=max(4,random.gauss(per,.7))
        e.step('UB' if on>0 else 'U'); on-=1; f+=1
        if e.wram[0xB]==0xC3 and e.room()==16: return f
    return None
C={}; mis=Counter(); keep=[]
while time.time()-T0<50:
    e.load(s); e.step('',random.randint(0,30)); way=random.choice(['left first','straight, gap','straight, touching'])
    if way=='left first': to(150+random.randint(-6,10),random.randint(279,288)); e.step('L',random.randint(40,90))
    ok=False
    for _ in range(4):
        if way=='straight, touching': to(160+random.randint(-6,6),random.randint(290,300)); e.step('U',random.randint(20,60))
        else: to(160+random.randint(-9,9),random.randint(287,303))
        e.step('',random.randint(5,60)); p=e.pos(); ok=hop('U')
        if ok: break
        e.step('',30)
    if not ok: mis[way+' no hit']+=1; continue
    d=saveto(3); m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2)
    if mash(first=random.randint(0,120)) is None: mis['mash no menu']+=1; continue
    e.step('U',60); d2=saveto(3); keep.append((way,p,d,d2)); C.setdefault((way,fc(d)[0],fc(d2)),Counter())['%02X'%d2[0x3D4]]+=1
pickle.dump(keep,open('../out/j4_%s%d.pkl'%(WHO,SD),'wb')); print(WHO,SD,dict(mis))
for k,v in sorted(C.items(),key=str): print('  ',k[0],'| first camera x',k[1],'| second camera',k[2],'| heights',dict(v))
