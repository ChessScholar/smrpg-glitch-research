from o1 import *
def items(e): return [x for x in bytes(e.wram[0x2940:0x295E])]
def toss(e,want):
    """in the item list: pick the item `want`, carry it to the trash can (last line of page 2), drop it"""
    L=items(e); i=L.index(want); assert i<15
    for _ in range(40):
        r=e.wram[0x92A]; pg=e.wram[0x935]
        if pg: pr(e,'L',2,40); continue
        if r==i: break
        pr(e,'D' if r<i else 'U',2,14)
    pr(e,'A',2,60); st=[]
    for _ in range(6):
        if e.wram[0x935]==1: break
        pr(e,'R',2,40)
    j=items(e).index(0xA0)
    for _ in range(40):
        r=e.wram[0x935]*15+e.wram[0x92A]
        if r==j: break
        pr(e,'D' if r<j else 'U',2,14)
    n=sum(x!=255 for x in L); pr(e,'A',2,70); return sum(x!=255 for x in items(e))==n-1, j, e.wram[0x92A], e.wram[0x935]
if __name__=='__main__':
    e=new(None); boot(e,[C1,P31]); loadslot(e,0); e.step('',300); pr(e,'X',2,110); pr(e,'A',2,110); print(bytes(items(e)).hex())
    print(toss(e,0x66)); png(e,'t0'); print(bytes(items(e)).hex())
