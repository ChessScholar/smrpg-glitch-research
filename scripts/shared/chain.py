from walk import *
def openswap(e):
    e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110)
def cur(e): return bytes(e.wram[0x926:0x930]).hex()
def sw(e,spot,member=2,log=False):
    """swap the party slot `member` (1 middle, 2 lower) with `spot` (spot=row+3)"""
    # left column: put the cursor on the member
    for _ in range(4):
        if e.wram[0x929]==member-1 : break
        e.step('D',2); e.step('',10)
    e.step('A',2); e.step('',12); e.step('R',2); e.step('',10); k=0
    while e.wram[0x92A]!=(spot-3)&0xFF and k<260: e.step('D',2); e.step('',8); k+=1
    e.step('A',2); e.step('',40)
    return k
def closem(e):
    for _ in range(4):
        e.step('B',2); e.step('',70)
        if e.wram[0xB]!=0xC3: break
    e.step('',60)
if __name__=='__main__':
    t=sys.argv[1]; e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'card_%s.st'%t),'rb'))); openswap(e); print('open',cur(e))
    e.step('D',2); e.step('',10); print('D',cur(e)); e.step('A',2); e.step('',12); print('A',cur(e)); e.step('R',2); e.step('',10); print('R',cur(e))
    e.step('D',2); e.step('',10); print('D',cur(e))
    k=0
    while e.wram[0x92A]!=222 and k<260: e.step('D',2); e.step('',8); k+=1
    print('at 222',k,cur(e)); src=bytes(e.wram[0xFA80+0x80*225:0xFA80+0x80*226]); e.step('A',2); e.step('',60); print('swapped',cur(e),'slot2==src',bytes(e.wram[0xFA80+0x100:0xFA80+0x180])==src,'party',party(e)); shot(e,os.path.join(OUT,'ch1_%s.png'%t))
    for b in 'DU': e.step(b,2); e.step('',12); print(b,cur(e))
