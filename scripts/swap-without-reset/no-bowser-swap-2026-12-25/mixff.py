"""button-made early save cut short over an all-FF slot. usage: mixff.py TAG SAVE"""
import sys,os,pickle
from lab import *
tag,n=sys.argv[1],int(sys.argv[2]); D=pickle.load(open(os.path.join(OUT,'mk_%s.pkl'%tag),'rb'))[n]
hit={}
for w,y in D.items():
    s=sum(y[:0x3C6])
    for c in range(0x3C6,0x453):
        if (s+0xFF*(0x7FC-c))&0xFFFF==0: hit.setdefault(c,[]).append(w)
        s+=y[c]
print(tag,n,'cuts that pass with no item change:',{'%X'%c:len(v) for c,v in sorted(hit.items())},'of',len(D),'hop timings')
best=[]
for w,y in D.items():
    t=sum(y[:0x3C6])
    for c in range(0x3C6,0x453):
        d=(-(t+0xFF*(0x7FC-c))+32768)%65536-32768; best.append((abs(d),d,-c,w)); t+=y[c]
best.sort(); _,d,c,w=best[0]; c=-c
if len(sys.argv)>3: c=int(sys.argv[3],16); d,w=min(((q[1],q[3]) for q in best if q[2]==-c),key=lambda q:abs(q[0]))
y=bytearray(D[w]); assert 0<=y[0xAF]+d<=255; y[0xAF]+=d; print('coin byte edited by',d)
card=bytearray(b'\xff'*0x2000); card[:c]=y[:c]; card[0x7FE]=0; card[0x7FF]=0
e=emu(tag); ok=boot_checkpoint(e,bytes(card)); N='ff_%s_%03d'%(tag,n); print('cut %X wait %d loads'%(c,w),ok,info(e)[1],'pos',e.pos(),'size',e.iram[0x32],'Swap',e.flag(0x7062,2),'0B=%02X'%e.wram[0xB],'timers',[hex(e.u16(e.bwram,0x301C+2*i)) for i in range(4)])
shot(e,os.path.join(OUT,N+'.png')); pickle.dump(e.save(),open(os.path.join(OUT,N+'.st'),'wb'))
if ok:
    e.step('X',2); e.step('',110); lst=list(e.wram[0x91C:0x925]); print('menu 0B=%02X list'%e.wram[0xB],lst); 
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    if e.wram[0x91C+e.wram[0x928]]==7:
        e.step('A',2); e.step('',110); rows=[]
        e.step('A',2); e.step('',20); e.step('R',2); e.step('',12)
        for _ in range(12): e.step('D',2); e.step('',8); rows.append(e.wram[0x92A])
        print('swap screen size',e.wram[0x925],'Down x12 rows',rows); shot(e,os.path.join(OUT,N+'_swap.png'))
