"""split.py : room number with the low byte of the new save's room and the high byte of the old save's room (cut 3C1)."""
import sys, pickle, random, os, time
from loadlab import *
w=int(sys.argv[1]); k=int(sys.argv[2]); t0=time.time()
SAVEROOMS=[int(x,16) for x in '007 010 021 031 03E 043 04A 04C 05F 060 070 084 089 08D 099 0A4 0B0 0B8 0C7 0C9 0D1 0E3 0ED 0FB 0FC 120 12D 131 13D 13E 148 151 157 16E 183 19B 19E 1B1 1C0 1C4 1D8 1E5 1ED 1FC 0DC 107 144'.split()]
OS=[0,1,2,3,4,5,6,9,10,11,13]
LATE=[0x0ED,0x131,0x13E,0x107,0x1FC,0x1FB,0x1B1,0x1D8,0x1C0,0x1C4,0x0FB,0x0FC,0x0DC,0x144,0x189,0x184,0x1A4,0x18D,0x1B8,0x199]
def main():
    e=new(w); st=pickle.load(open(FS,'rb')); out=open(os.path.join(OUT,'load','splitc%d.txt'%w),'w'); jobs=[]
    for o in OS:
        d=srm(o); hi=d[0x3C1]
        for lo in sorted(set(r&255 for r in SAVEROOMS)):
            r=lo|hi<<8
            if r in LATE and r!=(d[0x3C0]|hi<<8): jobs.append((o,r))
    for i,(o,r) in enumerate(jobs):
        if i%k!=w or time.time()-t0>85: continue
        d=srm(o); d[0x3C0]=r&255
        f=None; put(e,d,st)
        for t in (160,40,40,40,60,80,100):
            e.step('',t)
            if e.room() and rx.controllable(e): f=e.frame-st[1]; break
        if f is None: out.write('%03X O=%03d no control (room now %03X)\n'%(r,o,e.room())); out.flush(); continue
        s=e.save(); p=e.pos(); ext=[]
        for dr in 'RLUD':
            e.load(s); e.step(dr,40); q=e.pos(); ext.append(abs(q[0]-p[0])+abs(q[1]-p[1]) if e.room()==r else 999)
        best=None; seen=set(); far=0
        for t in range(3):
            e.load(s); rnd=random.Random(t)
            for j in range(26):
                e.step(rnd.choice(['RY','LY','UY','DY','RUY','LUY','RDY','LDY','RYB','UYB','LYB','DYB']),rnd.choice([12,24])); q=e.pos()
                if e.room()!=r: seen.add('%03X'%e.room()); break
                far=max(far,abs(q[0]-p[0])+abs(q[1]-p[1]))
        out.write('%03X O=%03d control %d pos %s walk %s far %d leaves to %s\n'%(r,o,f,p,ext,far,sorted(seen))); out.flush()
    out.write('done %.0fs jobs %d\n'%(time.time()-t0,len(jobs)))
main()
