"""all pairs of button-made saves: longest stretch of cuts that passes the checksum, party from the new file, story flags the route needs from the old"""
import sys,os,pickle
from paths import *
tag=sys.argv[1]; D=pickle.load(open(os.path.join(OUT,'mk_%s.pkl'%tag),'rb')); LO,HI=0x3C6,0x454
for o in (11,12,15):
    for n in (1,8,9,10):
        if n not in D or o not in D: continue
        best=[]; 
        for wn,y in D[n].items():
            for wo,x in D[o].items():
                s=sum(y[:LO])-sum(x[:LO]); run=0; 
                for c in range(LO,HI+1):           # cut c = bytes 0..c-1 new
                    if s%65536==0: run+=1
                    else:
                        if run: best.append((run,c-run,c-1,wn,wo))
                        run=0
                    s+=y[c]-x[c]
                if run: best.append((run,HI+1-run,HI,wn,wo))
        best.sort(reverse=True); tot=len(D[n])*len(D[o]); 
        if best:
            b=best[0]; k=sum(1 for q in best if q[1:3]==b[1:3]); print('%03d over %03d: best %d cuts %X-%X = %.0f us, waits new %d old %d, %d of %d timing pairs give it'%(n,o,b[0],b[1],b[2],b[0]*2.494,b[3],b[4],k,tot),'| next',[(q[0],'%X-%X'%q[1:3]) for q in best if q[1:3]!=b[1:3]][:2])
        else: print('%03d over %03d: none'%(n,o))
