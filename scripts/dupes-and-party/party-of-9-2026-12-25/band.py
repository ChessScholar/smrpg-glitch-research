"""FORCED party. Idle at the last menu of a fight, then win, once per 256-frame band of $3040. usage: band.py JP|US SAVE PARTY HI_FROM HI_TO [bonus keys e.g. '' L R]"""
import sys,json,os,glob
LOW=int(os.environ.get('LOW','0x62'),16); MAXT=int(os.environ.get('MAXT','14000'))
from lab import *
from predict import region
tag,sv,party,lo,hi=sys.argv[1],int(sys.argv[2]),[int(c) for c in sys.argv[3]],int(sys.argv[4]),int(sys.argv[5]); bonus=sys.argv[6] if len(sys.argv)>6 else ''
e=emu(tag); e.load(state(tag,sv)); e.iram[0x32]=len(party)
for i in range(12): e.iram[0x33+i]=party[i] if i<len(party) else 0
for k,n in json.load(open(sorted(glob.glob(os.path.join(STATES,'%s_%03db[0-9]*_*.json'%(tag,sv))))[-1]))['log']:
    for _ in range(n):
        e.step(k)
        if e.in_battle(): break
    if e.in_battle(): break
fc=lambda:e.iram[0x40]|e.iram[0x41]<<8
S0=bytes(e.wram[0x1F800:0x1F900])
def hp1():
    for k in range(8):
        p=0xFC00+0x80*k
        if e.wram[p]==0 and e.wram[p+0x13]|e.wram[p+0x14]: e.wram[p+0x11]=1; e.wram[p+0x12]=0
def win(mx=2500):
    """mash A until the EXP code has run (0832 loop area rewritten); returns frame count there"""
    c0=bytes(e.wram[0x820:0x834]); e.wram[0x830]=0xEE; e.wram[0x831]=0xEE
    for t in range(mx):
        hp1(); f=fc(); e.step('A' if t%24<3 else '')
        if e.wram[0x830]!=0xEE or e.wram[0x831]!=0xEE: return t,f
    return None
# find the last menu: latest point where idling 600 frames still leaves a normal win soon after
st=[]; c0=e.save()
e.wram[0x830]=0xEE; e.wram[0x831]=0xEE
for t in range(4000):
    if t%24==12: st.append(e.save())
    hp1(); e.step('A' if t%24<3 else '')
    if e.wram[0x830]!=0xEE: break
best=None
for s in reversed(st[-30:]):
    e.load(s); a=fc(); e.step('',500); 
    if fc()-a<480: continue
    r=win()
    if r and (best is None or r[0]<best[0]): best=(r[0],s)
    if best and len([1])and r and r[0]>best[0]+60: break
kill,base=best; print(tag,sv,sys.argv[3],'kill takes',kill,'frames')
e.load(base); e.step('',60); shot(e,os.path.join(OUT,'band_base_%s_%d.png'%(tag,sv))); e.load(base)
for h in range(lo,hi):
    want=h*256+LOW
    while fc()<want-kill: hp1(); e.step('',1)
    s=e.save(); b=bytes(e.wram[0x1F800:0x1F900]); r=win()
    if not r: print(h,'no win'); e.load(s); continue
    f=r[1]; e.step('',2); a=bytes(e.wram[0x1F800:0x1F900]); d1=[(i,b[i],a[i]) for i in range(256) if a[i]!=b[i]]
    lv=sum(e.wram[0x811+2*i] for i in range(0,8)) if 0 else None
    # finish the level-up screen
    done=0; t=0; seenlv=e.wram[0x834]|e.wram[0x835]<<8
    while t<MAXT and done<60:
        k='A' if t%40<3 else (bonus if bonus and t%40 in (20,21) else ''); e.step(k); t+=1
        done=done+1 if e.wram[0xB]==0xC0 and not e.in_battle() else 0
    z=bytes(e.wram[0x1F800:0x1F900]); d2=[(i,b[i],z[i]) for i in range(256) if z[i]!=b[i] and i!=0xAF or i in(0xAF,0xB0) and z[i]!=b[i]]
    ok=done>=60; e.step('',60); mv=controllable(e) if ok else False
    if d2 and d2!=[x for x in d2 if x[0]==0xAF] or not mv: print('hi %d (%.0f-%.0f s) count %04X'%(h,h*256/60.1,(h*256+255)/60.1,f),'EXP:',' '.join('%s:%02X>%02X'%(region(i),x,y) for i,x,y in d1),'| END t%d move %s:'%(t,mv),' '.join('%s:%02X>%02X'%(region(i),x,y) for i,x,y in d2))
    e.load(s)
print('swept',lo,hi)
