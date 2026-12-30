"""FORCED party size test. One headless Snes9x. usage: p9.py JP|US menu|fight SAVE PARTY(digits) [wait_until_frame_count]
Party is edited in I-RAM $3032-; fights also set every enemy's HP to 1. Everything else is buttons."""
import sys,json,os
from lab import *
import expmodel as M
tag,mode,sv,party=sys.argv[1],sys.argv[2],int(sys.argv[3]),[int(c) for c in sys.argv[4]]
target=int(sys.argv[5]) if len(sys.argv)>5 else 0
name='%s_%s_%03d_%s_%d'%(tag,mode,sv,sys.argv[4],target)
e=emu(tag); e.load(state(tag,sv))
def poke():
    e.iram[0x32]=len(party)
    for i in range(12): e.iram[0x33+i]=party[i] if i<len(party) else 0
def snap(): return dict(F800=bytes(e.wram[0x1F800:0x1FC00]),flags=bytes(e.bwram[0x3000:0x3200]),iram=bytes(e.iram[0x30:0x40]))
def diff(a,b):
    o=[]
    for k in a: o+=['%s+%X:%02X>%02X'%(k,i,x,y) for i,(x,y) in enumerate(zip(a[k],b[k])) if x!=y]
    return o
poke(); s0=snap(); print(name,'start',info(e)[1])
if mode=='menu':
    e.step('X',2); e.step('',110); n=e.wram[0x91B]; lst=list(e.wram[0x91C:0x91C+min(n,9)]); print('menu %02X entries'%e.wram[0xB],lst); shot(e,os.path.join(OUT,name+'_m.png'))
    for i in range(len(lst)):
        for _ in range(12):
            if e.wram[0x928]==i: break
            e.step('D',2); e.step('',14)
        c=e.save(); e.step('A',2); e.step('',110); shot(e,os.path.join(OUT,name+'_m%d.png'%i)); a=snap()
        for k in 'DRULLRDU': e.step(k,2); e.step('',20)      # look at every page
        shot(e,os.path.join(OUT,name+'_m%db.png'%i)); print(' entry',lst[i],'changed',diff(s0,a),diff(s0,snap())); e.load(c)
    e.step('B',2); e.step('',120); print('closed: 0B=%02X'%e.wram[0xB],'changed',diff(s0,snap()),'can move',controllable(e))
else:
    import glob; log=json.load(open(sorted(glob.glob(os.path.join(STATES,'%s_%03db[0-9]*_*.json'%(tag,sv))))[0]))['log']; rooms=[e.room()]
    for k,n in log:
        for _ in range(n):
            e.step(k)
            if e.room()!=rooms[-1]: rooms.append(e.room())
            if e.in_battle(): break
        if e.in_battle(): break
    print('rooms walked',[hex(r) for r in rooms],'battle',e.in_battle(),'party now',list(e.iram[0x32:0x3F]))
    if not e.in_battle(): sys.exit('no fight started')
    fc=lambda:e.iram[0x40]|e.iram[0x41]<<8
    b0=snap(); print('changed before the fight',diff(s0,b0)); prev=None; hit=None; t=0; done=0
    while t<int(os.environ.get('TMAX','9000')):
        for k in range(8):
            p=0x0FC00+0x80*k
            if e.wram[p]==0 and e.wram[p+0x13]|e.wram[p+0x14]: e.wram[p+0x11]=1; e.wram[p+0x12]=0
        b='A' if fc()>=target and t%24<3 or hit and t%40<3 else ''
        prev=(bytes(e.wram),bytes(e.iram),fc()); e.step(b); t+=1
        if hit is None and bytes(e.wram[0x1F800:0x1F8D0])!=prev[0][0x1F800:0x1F8D0] and e.wram[0x812]==1 and e.wram[0x810]|e.wram[0x820]!=0xFF and prev[0][0x830:0x832]!=bytes(e.wram[0x830:0x832]) or hit is None and e.wram[0x830:0x832]!=[0,0] and bytes(prev[0][0x820:0x840])!=bytes(e.wram[0x820:0x840]):
            w,i=bytearray(prev[0]),bytearray(prev[1]); exp=e.wram[0xFA02]|e.wram[0xFA03]<<8
            lv,c,end,ids=M.run(tag,w,i,exp); hit=t
            want=['%X:%02X>%02X'%(a-0x1F800,prev[0][a],w[a]) for a in range(0x1F800,0x1F900) if w[a]!=prev[0][a]]
            got=['%X:%02X>%02X'%(a-0x1F800,prev[0][a],e.wram[a]) for a in range(0x1F800,0x1F900) if e.wram[a]!=prev[0][a]]
            print('EXP code at t',t,'frame count',prev[2],hex(prev[2]),'exp',exp,'count',e.wram[0x830]|e.wram[0x831]<<8,'model',c,end); print('  predicted',want); print('  got      ',got); shot(e,os.path.join(OUT,name+'_exp.png'))
        if hit and (t-hit)%400==0 and (t-hit)<=3600: shot(e,os.path.join(OUT,name+'_lv%d.png'%((t-hit)//400)))
        if e.wram[0xB]==0xC0 and not e.in_battle() and hit: done+=1
        if done>200: break
    print('end t',t,'0B=%02X'%e.wram[0xB],'in battle',e.in_battle(),'can move',done and controllable(e)); print('total change from before the fight',diff(b0,snap())); print(info(e))
    shot(e,os.path.join(OUT,name+'_end.png')); pickle.dump(e.save(),open(os.path.join(OUT,name+'.st'),'wb'))
