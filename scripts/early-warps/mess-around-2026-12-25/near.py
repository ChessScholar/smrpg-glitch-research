"""near.py : split rooms again, with Mario saved a little left, right, above or below in the old file (he can hit the block from any side)."""
import sys, pickle, os, time
from loadlab import *
w=int(sys.argv[1]); k=int(sys.argv[2]); t0=time.time()
e=new(w); st=pickle.load(open(FS,'rb')); out=open(os.path.join(OUT,'load','near%d.txt'%w),'w'); jobs=[]
for r,OL in ((0x0ED,[0,1,2,4,6,9,10]),(0x0E5,[2,4,6]),(0x131,[3,5,11,13]),(0x160,[3,5,11,13]),(0x121,[3,5,11])):
    for o in OL:
        for dx in (-24,-12,0,12,24):
            for dy in (-12,-6,0,6,12): jobs.append((r,o,dx,dy))
for i,(r,o,dx,dy) in enumerate(jobs):
    if i%k!=w or time.time()-t0>70: continue
    d=srm(o); d[0x3C0]=r&255
    for a,v in ((0x3D0,dx),(0x3D2,dy)):
        x=(d[a]|d[a+1]<<8)+v*16; d[a]=x&255; d[a+1]=x>>8&255
    put(e,d,st); f=None
    for t in (165,60,120):
        e.step('',t)
        if e.room() and rx.controllable(e): f=e.frame-st[1]; break
    if f: out.write('%03X O=%03d dx%+d dy%+d control %d pos %s room %03X\n'%(r,o,dx,dy,f,e.pos(),e.room())); out.flush()
out.write('done %.0fs of %d jobs\n'%(time.time()-t0,len(jobs)))
