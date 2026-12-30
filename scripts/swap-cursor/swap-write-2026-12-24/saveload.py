# save at the block with buttons, then power cycle and load it. Everything stays in emulated memory (no file written to any saves folder)
import sys, os, pickle, time
from lab import *
t,f=sys.argv[1],sys.argv[2]; e=emu(t); e.load(pickle.load(open(os.path.join(OUT,f.replace('*',t)),'rb'))); ok=0
sv=e.save(); inv=lambda:bytes(e.wram[S:S+0xB5]); a=inv()
for d,n in [(d,n) for n in range(6,40,2) for d in ('R','DR','D')]:
    e.load(sv); e.step(d,n); e.step('',4); p=e.pos()
    if not (44<=p[0]<=52 and 113<=p[1]<=121): continue
    for i in range(40): e.step('U'+('B' if i<16 else ''))
    e.step('',120)
    if e.wram[0xB]==0xC3: ok=1; break
print(t,f,'save menu',ok,'at',p,flush=True)
if ok:
    m0=bytes(e.bwram); shot(e,os.path.join(OUT,'sl_%s_menu.png'%t))
    for k in range(6):
        e.step('A',2); e.step('',70); m1=bytes(e.bwram); d=[i for i in range(len(m1)) if m1[i]!=m0[i] and i>=0x0 and i<0x2000]
        print('  A',k+1,'changed bytes in save area',len(d),(hex(d[0]),hex(d[-1])) if d else '',flush=True)
        if len(d)>4: break
    e.step('',200); srm=bytes(e.bwram); q=boot_checkpoint(e,srm); e.step('',60); b=inv()
    print('  reloaded',q,'room %03X'%e.room(),e.pos(),'party',bytes(e.iram[0x32:0x38]).hex(),'inventory+stats identical:',a==b,[('%02X:%02X>%02X'%(i,a[i],b[i])) for i in range(0xB5) if a[i]!=b[i]][:12]); shot(e,os.path.join(OUT,'sl_%s_%s.png'%(t,f.split('_')[0]+f[-6:-3])))
