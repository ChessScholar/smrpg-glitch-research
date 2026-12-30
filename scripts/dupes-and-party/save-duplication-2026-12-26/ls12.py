from ls4 import *
import itertools
d=open('../out/two_lazy_9700.bin','rb').read(); e=new(None); boot(e,[d]); loadslot(e,0); e.step('',300); pr(e,'X',3,120)
for i in range(3): pr(e,'D',3,20)
pr(e,'A',3,80); arm=lambda:(B(e)[0x0D],B(e)[60+0x0D],B(e)[20+0x0D])
def wear(who):
    """cursor column = 9 lines, 3 per member; armor = 2nd line"""
    s0=e.save(); idx={0:1,3:4,1:7}[who]
    for i in range(idx): pr(e,'D',3,24)
    pr(e,'A',3,50); pr(e,'R',3,30); s=e.save()
    for n in range(10):
        e.load(s)
        for i in range(n): pr(e,'D',3,20)
        pr(e,'A',3,60)
        if B(e)[20*who+0x0D]==0x46: return n
    return None
def reopen():
    for i in range(4): pr(e,'B',3,60)
    if mode(e)==0xC0: pr(e,'X',3,120); [pr(e,'D',3,20) for i in range(3)]
    else: pass
    pr(e,'A',3,80)
print('before',[hex(x) for x in arm()]); print('Mario',wear(0),[hex(x) for x in arm()]); png(e,'wr0')
for i in range(5): pr(e,'B',3,60)
print(hex(mode(e))); pr(e,'X',3,120); [pr(e,'D',3,20) for i in range(3)]; pr(e,'A',3,80); print('Geno',wear(3),[hex(x) for x in arm()]); png(e,'wr1')
