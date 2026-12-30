# FORCED full mine cart ride, live flags 40:3000-30FF before the ride against after it, and every change during it
from packs import *
part=int(sys.argv[1]); keys=[[''],['A','','','R','B',''],['Y','','L','','D']][part]
e=new(); s=state('JP',25); random.seed(5+part); prep(e,s,0,0,0,(0xFD,0x4E,0xFE)); T=time.time()
ref=bytes(e.bwram[0x3000:0x3200]); swap0=e.bwram[0x3062]; f=0; seen=0; ch={}; seenC3=0
e.bwram[0x3062]&=0xFB; ref=bytes(e.bwram[0x3000:0x3200])
while f<17000 and time.time()-T<50:
    k=random.choice((4,10,20)); e.step(random.choice(keys),k); f+=k; m=e.wram[0xB]
    if m==0xC3: seenC3=1
    cur=bytes(e.bwram[0x3000:0x3200])
    if cur!=ref:
        for i in range(0x200):
            if cur[i]!=ref[i]: ch.setdefault('%04X'%(0x7000+i),[]).append((f,'%02X'%m,ref[i],cur[i]))
        ref=cur
    if seenC3 and m==0xC0: seen+=k
    if seen>120: break
print('keys',part,'frames',f,'came back to the field',seen>0,'swap byte before (cleared by hand) %02X after %02X'%(swap0&0xFB,e.bwram[0x3062]),{a:(len(v),v[0],v[-1][3]) for a,v in ch.items()},'%d s'%(time.time()-T))
