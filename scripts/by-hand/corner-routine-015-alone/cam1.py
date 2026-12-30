"""random walk away from the block, come back by pushing into the corner, stand still, hop with Up held, save. which bytes 3C8-3E7 come out?"""
import sys,time,random
from b2 import *
slot,seed,how=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; random.seed(seed); load(slot); e.step("",245); base=e.save(); T=time.time()
from collections import Counter
C=Counter(); ex={}
def hopsave(hold):
    """hop, save over slot 4 (used: no / empty), return 2046 bytes"""
    e.step(hold+'B',8)
    for f in range(80):
        e.step(hold)
        if e.wram[0xB]==0xC3: break
    else: return None
    e.step('',60); a0=bytes(e.bwram[:0x2000])
    for k in ('D','R','A','U','A','A'):
        e.step(k,2); e.step('',22); z=bytes(e.bwram[:0x2000])
        if any(z[s*0x800+1:s*0x800+0x7FC]!=a0[s*0x800+1:s*0x800+0x7FC] for s in range(4)): break
    e.step('',10); z=bytes(e.bwram[:0x2000])
    for s in range(4):
        if z[s*0x800+1:s*0x800+0x7FC]!=a0[s*0x800+1:s*0x800+0x7FC]: return z[s*0x800:s*0x800+0x7FE]
    return None
if __name__=='__main__':
    while time.time()-T<32:
        e.load(base)
        for _ in range(random.randint(1,4)): e.step(random.choice(['R','DR','D','UR','DL','RY','DRY']),random.randint(5,45))
        if e.room()!=0x151: continue
        e.step('',random.randint(0,30))
        if how=='LUL': e.step('L',random.randint(60,110)); e.step('U',random.randint(60,100))
        elif how=='UL': e.step('UL',random.randint(110,160)); e.step('U',random.randint(20,60))
        elif how=='UL_L_U': e.step('UL',random.randint(100,140)); e.step('L',random.randint(30,60)); e.step('U',random.randint(60,90))
        p=(e.u16(e.bwram,0x2000),e.u16(e.bwram,0x2002),e.pos()[2]); e.step('U',random.randint(20,60)); d=hopsave('U')
        key=(hex(p[0]),hex(p[1]),p[2],d[0x3C8:0x3D4].hex()+'|'+d[0x3D8:0x3E8].hex() if d else None); C[key]+=1
    print('slot',slot,how,'runs',sum(C.values()))
    for k,n in C.most_common(7): print(n,k)
