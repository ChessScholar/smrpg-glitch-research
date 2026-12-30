"""matrix.py w k part : every save room as new save (low byte) x every save room as old save (high byte and position)."""
import sys, pickle, os, time
from loadlab import *
CELL={}
import smrpg_static as S
rom=S.Rom(ROMS['JP'],'names.json')
for n in range(512):
    for o in rom.npcs(n):
        for q in o['instances']:
            if q.get('event')==80 and o['engage']==0: CELL[n]=(q['x'],q['y'],q['z'])
EARLY=[0x010,0x031,0x04C,0x1E5,0x148,0x03E,0x12D,0x1ED,0x043,0x04A,0x05F,0x0E3,0x060,0x021,0x151,0x120]
w,k,part=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; t0=time.time()
jobs=[]
for o in sorted(CELL):
    for lo in sorted(set(r&255 for r in CELL)):
        r=lo|(o&0x100)
        news=[x for x in CELL if x&255==lo and x!=r]          # rooms whose save gives this low byte with the other high byte
        if not news: continue
        early=o in EARLY and any(x in EARLY for x in news)
        if (part=='early')==early: jobs.append((r,o,news))
if __name__=='__main__':
    e=new(w); st=pickle.load(open(FS,'rb')); out=open(os.path.join(OUT,'load','matrix_%s_%d.txt'%(part,w)),'w'); base=srm(10)
    for i,(r,o,news) in enumerate(jobs):
        if i%k!=w: continue
        if time.time()-t0>float(sys.argv[4]) : out.write('stopped at job %d\n'%i); break
        cx,cy,cz=CELL[o]; d=bytearray(base); d[0x3C0]=r&255; d[0x3C1]=r>>8
        x=(cx*32+(16 if cy&1 else 0))*16; y=(cy*8-3)*16; z=int((246.8+16*cz)*16)
        for a,v in ((0x3D0,x),(0x3D2,y),(0x3D4,z)): d[a]=v&255; d[a+1]=v>>8
        put(e,d,st); f=None
        for t in (165,60,120):
            e.step('',t)
            if e.room() and rx.controllable(e): f=e.frame-st[1]; break
        if f: out.write('%03X from %s over %03X control %d pos %s room %03X\n'%(r,'/'.join('%03X'%x for x in news),o,f,e.pos(),e.room())); out.flush()
    out.write('done %.0fs of %d jobs\n'%(time.time()-t0,len(jobs)))
