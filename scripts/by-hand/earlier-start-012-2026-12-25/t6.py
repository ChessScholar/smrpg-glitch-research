# watch $7000-$7043 while Mario runs about: does touching a field enemy change $7006?
import sys,random,time
from lab import *
n=int(sys.argv[1]); e=emu('JP'); s=state('JP',n); e.load(s); e.step('',5); base=e.save(); T=time.time(); rnd=random.Random(n)
V=lambda: bytes(e.bwram[0x3000:0x3044]); seen=set()
while time.time()-T<40:
    e.load(base); v=V()
    for k in range(120):
        e.step(rnd.choice(['U','D','L','R','UL','UR','DL','DR','YUL','YUR','YDL','YDR','YR','YL','UB','B']),rnd.randint(8,40)); q=V(); m=e.wram[0xB]
        if q[6:8]!=v[6:8]:
            key=(e.room(),v[6:8].hex(),q[6:8].hex())
            if key not in seen: seen.add(key); print(n,'room',hex(e.room()),'pos',e.pos(),'mode %02X'%m,'7006',v[6:8].hex(),'->',q[6:8].hex(),'k',k,flush=True)
        v=q
        if m not in(0xC0,): e.step('A',3)
print(n,'done',V()[:16].hex())
