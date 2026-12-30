# wide check: all of WRAM, BW-RAM and I-RAM after leaving the menu, attack move against Therapy (a legal heal) with the same presses
from b5 import *
def run(x):
    openm(list(range(6))+[x],(100,100,100)); press(e,'A',2,60); press(e,'U',2,20); press(e,'A',2,90); quick(); return bytes(w[0:0x20000]),bytes(e.bwram[0:len(e.bwram)]),bytes(e.iram[0:0x800])
def rng(a,b):
    o=[]; 
    for i,(p,q) in enumerate(zip(a,b)):
        if p!=q:
            if o and i-o[-1][1]<=8: o[-1][1]=i; o[-1][2]+=1
            else: o.append([i,i,1])
    return ['%05X-%05X(%d)'%tuple(r) for r in o]
ref=run(6); again=run(6); print(tag,'Therapy twice identical:',ref==again)
for x in (24,20,12,8,17,23,25):
    r=run(x); q=[z for z in rng(ref[0],r[0]) if int(z[:5],16)>=0x1000]; import collections; pg=collections.Counter(int(z[:5],16)>>8 for z in q); hi=[z for z in q if int(z[:5],16)>=0x10000]
    print(' %-10s'%SP[x],'WRAM pages from 7E:1000',{'%03X'%k:v for k,v in sorted(pg.items())},'| 7F',hi,'| BW flags 7000-71FF',[z for z in rng(ref[1][0x3000:0x3200],r[1][0x3000:0x3200])],'| party',ref[2][0x32:0x38]==r[2][0x32:0x38])
print('%.0fs'%(time.time()-T0))
