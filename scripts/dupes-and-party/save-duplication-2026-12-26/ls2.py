from ls1 import *
for L in (0x1A2,0x1A1,0x1A3): print('%03X'%L,[(q.get('event'),cell_center(q['x'],q['y']),q['z']) for o in R.npcs(L) for q in o['instances']])
fl=lambda e:'708E=%02X 708F=%02X bag %s gear %s'%(e.bwram[0x308E],e.bwram[0x308F],B(e)[0x92:0x9A].hex(),B(e)[0x64:0x6C].hex())
def talkto(e,xy,r=26):
    if not nav(e,lambda e:abs(e.pos()[0]-xy[0])+2*abs(e.pos()[1]-xy[1])<=r*2,xy,maxn=500,jump=False): return 'no way'
    return talknear(e)
if __name__=='__main__':
    e=new(None); ld(e,'ls_1A1'); print(to(e,0x1A2)); calm(e); png(e,'lt0'); xy=[cell_center(q['x'],q['y']) for o in R.npcs(0x1A2) for q in o['instances'] if q.get('event')==2392][0]
    for i in range(4):
        print(i,talkto(e,xy),end=' '); n=mash(e,9000); print('mash',n,st(e),fl(e),'%.0fs'%(time.time()-T),flush=True); png(e,'lt%d'%(i+1))
        if e.room()!=0x1A2: break
    sv(e,'ls_grown')
