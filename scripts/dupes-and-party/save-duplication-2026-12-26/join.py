from trav import *
import time
st=lambda e:'room %X %s mode %02X 113=%02X 7081=%02X 7082=%02X party %s f%d'%(e.room(),e.pos(),mode(e),e.iram[0x113],e.bwram[0x3081],e.bwram[0x3082],bytes(e.iram[0x32:0x38]).hex(),e.frame)
def mashab(e,maxf=6000):
    """A and B by turns until Mario is free"""
    for i in range(maxf):
        e.step('A' if i%24<2 else 'B' if 12<=i%24<14 else '',1)
        if i%48==47 and mode(e)==0xC0 and e.iram[0x113]==0xFF and controllable(e): return i
    return -1
def mallow(e):
    """from the town square by the inn: walk to him, talk, play the scene"""
    p=nav(e,lambda e:abs(e.pos()[0]-412)+abs(e.pos()[1]-766)<30 and e.pos()[2]==64,(412,766),maxn=500,jump=False)
    go(e,412,766,40); assert talknear(e); f=e.frame; n=mashab(e,9000); return n,e.frame-f
if __name__=='__main__':
    e=new(None); ld(e,'m_t2'); print(mallow(e),st(e)); png(e,'v1'); sv(e,'m_joined'); print(inf(e))
