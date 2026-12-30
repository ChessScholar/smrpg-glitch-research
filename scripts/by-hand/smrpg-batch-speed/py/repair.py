"""odds per try, 015 alone: old save from the file (height 45) or remade by hand with the same timed press"""
from odds2 import *
t=Tab('../tables/card_ON_b.pkl'); O=t.sl[0]
def old(h): d=bytearray(O); d[0x3D4]=h; s=(0xFFFF-sum(d[:0x7FC]))&0xFFFF; d[0x7FC]=s&255; d[0x7FD]=s>>8; return bytes(d)
def run(g,sd,h): t.sl[0]=old(h); CACHE.clear(); return odds(t,g,sd,(0,))['HIT']
for sd in (1,1.5,2):
    H=defaultdict(float)
    for k,p in t.pk(sd).items(): H[t.new(k)[0x3D4]]+=p
    H={h:p for h,p in H.items() if p>.002}
    print('jump spread',sd,' '.join('%d ms: file 1 in %.0f, remade 1 in %.0f;'%(g,1/run(g,sd,0x45),sum(H.values())/sum(p*run(g,sd,h) for h,p in H.items())) for g in (5,10,20)),'lowest height %.0f%%'%(100*H[0x45]))
