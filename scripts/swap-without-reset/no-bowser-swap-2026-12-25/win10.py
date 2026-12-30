"""same pairs, any item or coin change allowed: longest stretch of equal bytes, and the sum change needed before it"""
import sys,os,pickle
from paths import *
tag=sys.argv[1]; D=pickle.load(open(os.path.join(OUT,'mk_%s.pkl'%tag),'rb')); LO,HI=0x3C6,0x454
for o in (11,12,15):
    for n in (1,8,9,10):
        if n not in D or o not in D: continue
        best=(0,)
        for wn,y in D[n].items():
            for wo,x in D[o].items():
                st=LO
                for c in range(LO,HI+1):
                    if c==HI or y[c]!=x[c]:
                        w=c-st+1
                        if w>best[0]: best=(w,st,c,sum(y[:st])-sum(x[:st]),wn,wo)
                        st=c+1
        print('%03d over %03d: %d cuts %X-%X %.0f us, new sum minus old %d'%(n,o,best[0],best[1],best[2],best[0]*2.494,best[3]))
