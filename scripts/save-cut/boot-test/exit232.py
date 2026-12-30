# Short: where is the far exit of L232, and does it work from mixed/D? FORCED placement next to it, then buttons.
import sys,os,json,pickle,time
from lab import *
import smrpg_static as S0, d232_state
LN=json.load(open('names.json'))['LevelNames']; t=sys.argv[1]; T=time.time()
R=S0.Rom(ROMS[t]); F=[f for f in R.fields(232)[2]]
for f in F: print('field',{k:f[k] for k in f if k in('x','y','z','event','h','w','len','dir')})
print('exits',[{k:x[k] for k in x if k!='raw'} for x in R.exits(232)][:4])
e=emu(t); d232_state.go(e,t); base=e.save(); pickle.dump(base,open(os.path.join(OUT,t+'_D232.st'),'wb')); print('setup s %.1f'%(time.time()-T))
hit=None
for f in [f for f in F if f['event']==2437]:
    fx,fy,fz=f['x']*32+16+16*(f['y']&1),f['y']*8,f['z']*16; print('exit field at',fx,fy,fz)
    for ox,oy in ((24,24),(40,40),(24,-24),(-24,24),(48,16),(0,40)):
        for d in ('UL','L','U','UR','DL','R','D'):
            e.load(base); e.setpos(fx+ox,fy+oy,fz); e.step('',6); p0=e.pos()
            for k in range(45):
                e.step(d,1)
                if e.room()!=232 or e.iram[0x115] or e.ev(0x306E-0x3000+0x7000)&0x80 or e.wram[0xB]!=0xC0: break
            if e.room()!=232 or e.iram[0x115]: hit=(ox,oy,d,p0,e.pos(),k); break
        if hit: break
    if hit: break
print('exit used',hit)
if hit:
    e.step('',400); print('after: room',e.room(),LN[e.room()] if e.room()<len(LN) else '','wram0B %02X'%e.wram[0xB],'706E %02X'%e.ev(0x706E),'party',bytes(e.iram[0x32:0x38]).hex()); shot(e,os.path.join(OUT,t+'_Dmap.png')); pickle.dump(e.save(),open(os.path.join(OUT,t+'_Dmap.st'),'wb'))
print('total s %.1f'%(time.time()-T))
