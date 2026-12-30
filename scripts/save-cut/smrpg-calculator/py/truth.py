import sys,json; sys.path.insert(0,'py')
from dump import P
def ok(m,O): # the game's own check on the mixed file: sum of 000-7FB plus the OLD file's check value
    return (sum(m)&0xFFFF)^0xFFFF==O[0x7FC]|O[0x7FD]<<8
out={}
import itertools
pre=[list(itertools.accumulate(d[:0x7FC],initial=0)) for _,d in P]
for a in range(55):
    for o in range(55):
        if a==o: continue
        N,O=P[a][1],P[o][1]; want=(O[0x7FC]|O[0x7FD]<<8)^0xFFFF
        df=[i for i in range(0x7FC) if N[i]!=O[i]]; r=[]
        for c in range(df[0]+1,df[-1]+1):
            if (pre[a][c]+pre[o][0x7FC]-pre[o][c])&0xFFFF==want:
                if r and r[-1][1]==c-1: r[-1][1]=c
                else: r.append([c,c])
        out['%d-%d'%(a,o)]=[pre[o][0x3C0]-pre[a][0x3C0],r]
json.dump(out,open('web/truth.json','w'),separators=(',',':'))
print(len(out),'pairs; with a stretch of 11 or more:',[(k,v[0],max(y-x+1 for x,y in v[1])) for k,v in out.items() if v[1] and max(y-x+1 for x,y in v[1])>=11][:40])
# slow direct check of the shortcut on a few mixed files
import random; random.seed(3)
for k in random.sample(sorted(out),12):
    a,o=map(int,k.split('-')); N,O=P[a][1],P[o][1]
    for x,y in out[k][1][:4]: assert ok(N[:x]+O[x:0x7FC],O) and ok(N[:y]+O[y:0x7FC],O)
print('direct check fine')
