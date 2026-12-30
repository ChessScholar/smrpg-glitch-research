# Smallest button-reachable change that makes a pre-Bowyer file match a post-Bowyer one (coins in both, consumables used up in the early one)
import sys
from itertools import combinations
from bowyer import S,runs
from build import mix,ck,seal,put,US
rom=open(sys.argv[1],'rb').read(); nm=lambda i:rom[0x3A46EF+15*i:0x3A46EF+15*i+15].decode('latin1').strip()
c0=lambda d:d[0xAF]+d[0xB0]
def coins(t,cur): # coin count nearest to cur whose two bytes add up to t
    o=[c for c in range(1000) if (c&255)+(c>>8)==t]; return min(o,key=lambda c:abs(c-cur)) if o else None
def fix(e,l,D):
    its=[(i,e[i]) for i in range(0x82,0xA0) if 0x60<=e[i]<0xFF]
    for r in range(len(its)+1):
        best=None
        for cb in combinations(its,r) if r<4 else [tuple(sorted(its,key=lambda t:t[1])[:r])]:
            need=-D-sum(255-v for _,v in cb)            # still to add to new, or take from old
            for x in range(0,258):                     # target coin byte sum in old
                n=need-(c0(l)-x)+c0(e)
                if 0<=n<=257:
                    a,b=coins(n,e[0xAF]|e[0xB0]<<8),coins(x,l[0xAF]|l[0xB0]<<8)
                    if a is None or b is None: continue
                    cost=abs(a-(e[0xAF]|e[0xB0]<<8))+abs(b-(l[0xAF]|l[0xB0]<<8))
                    if best is None or cost<best[0]: best=(cost,cb,a,b)
        if best: return best
def bag(d): return [nm(v) for v in d[0x82:0xA0] if v!=0xFF]
if __name__=='__main__':
    e=S[10][2]; print('010 bag:',bag(e),'coins',e[0xAF]|e[0xB0]<<8)
    for en in(9,10):
      for ln in(11,12):
        e,l=S[en][2],S[ln][2]; n,a,b,D=max(runs(e,l)); f=fix(e,l,D)
        print('%03d over %03d: %d cuts %X-%X new-old %d ->'%(en,ln,n,a,b,D),f and 'use up %s; early coins %d (was %d), late coins %d (was %d)'%([nm(v) for _,v in f[1]],f[2],e[0xAF]|e[0xB0]<<8,f[3],l[0xAF]|l[0xB0]<<8))
    e,l=S[10][2],S[12][2]; n,a,b,D=max(runs(e,l)); f=fix(e,l,D)
    for v,(e,l) in(('JP',(e,l)),('US',(US[10],US[12]))):
        x,y=bytearray(e),bytearray(l)
        for i,_ in f[1]: x[i]=0xFF
        x[0xAF],x[0xB0]=f[2]&255,f[2]>>8; y[0xAF],y[0xB0]=f[3]&255,f[3]>>8; seal(x);seal(y)
        ok=[k for k in range(0x3C8,0x45F) if ck(mix(x,y,k))]; k=(ok[0]+ok[-1])//2; m=mix(x,y,k)
        print(v,'passing cuts %X-%X (%d) mid %X: n%d %s 706E.4=%d 7083.6=%d 7062.2=%d room %d'%(ok[0],ok[-1],len(ok),k,m[0x3C2],list(m[0x3C3:0x3C8]),m[0x45E]>>4&1,m[0x473]>>6&1,m[0x452]>>2&1,m[0x3C0]|m[0x3C1]<<8))
        print('   flag bytes left early-valued:',' '.join('$%04X:%02X(late %02X)'%(0x7000+i-0x3F0,x[i],y[i]) for i in range(0x3F0,k) if x[i]!=y[i]))
        put('D_%s_MarioMallow_706E_cut%X.srm'%(v,k),m)
