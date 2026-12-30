"""setup.py START OUT SEED : from two normal saves (slot 1 old, slot 2 new) to a card with height 45 in every slot. Buttons only, uneven like a person.
corner walk + save on slot 2 and slot 1, then load, hold Up, B, save: slot 2, slot 1, 3, 4. After each save the file is looked at (as with a card reader) and the save is done again if height or camera is wrong."""
import importlib,os; T=importlib.import_module('try'); from cam import *
from v import human,boxz
CAMOK=bytes.fromhex('50fa50fa50fa50fa88ff88ff88ff88ff')
def saveon(L,tg):
    """save on a slot and wait until it is done"""
    e,r=L.e,L.rng
    if not L.ready(): return False
    L.st('',r.randint(8,40)); 
    if not L.pick(tg): return False
    L.st('A',r.randint(3,6)); L.st('',r.randint(30,50))
    if e.wram[0x964]==1:
        L.st('U',r.randint(3,6)); L.st('',r.randint(12,40)); L.st('A',r.randint(3,6))
    L.st('',r.randint(150,240)); e.lib.retro_reset(); return L.tofs()
def corner(L,sl):
    """load a slot, out of the inn room, back in, tap Up, Left, Up, Left, Up, B when the box comes down, save on the same slot"""
    e,r=L.e,L.rng; f0=e.frame
    if not L.pick(sl): return 'pick'
    e.step('A',4); e.step('',300)
    if not settle(e): return 'load'
    for way,rm in (('D',False),('U',True)):
        for i in range(500):
            e.step(way,1)
            if (e.room()==0x151)==rm and e.room(): break
        else: return 'door '+way
        e.step('',r.randint(1,25))
        if not settle(e): return 'settle'
    if not human(e,0x151,'uLULU',r): return 'walk'
    q=boxz(e,0x151); p=0
    for i in range(200):
        z=e.bwram[q[0]]|e.bwram[q[0]+1]<<8
        if z<q[1] and p==q[1]: break
        p=z; e.step('U',1)
    e.step('U',max(1,round(r.gauss(64+6,2)))); e.step('UB',r.randint(3,8))
    for i in range(90):
        if mode(e)!=0xC0: break
        e.step('U',1)
    else: return 'no jump'
    L.n+=e.frame-f0
    return 'ok' if saveon(L,sl) else 'save'
def reload(L,frm,to,sd=1):
    if not L.pick(frm): return False
    k=L.jump(sd); return k and saveon(L,to)
def setup(L,log=print):
    e=L.e; good=lambda i,h=None: T.ok(T.S(e,i)) and T.S(e,i)[0x3D8:0x3E8]==CAMOK and (h is None or T.S(e,i)[0x3D4]==h); tr=0
    for sl in (1,0):
        for t in range(8):
            keep=bytes(e.bwram[:0x2000]); r=corner(L,sl); tr+=1; log('corner walk slot',sl+1,r,'height %02X camera %s'%(T.S(e,sl)[0x3D4],T.S(e,sl)[0x3D8:0x3E8].hex()[:4]+'/'+T.S(e,sl)[0x3E0:0x3E2].hex()))
            if r!='ok': e.lib.retro_reset(); L.tofs(); continue
            if good(sl): break
        else: return False
    for frm,to in ((1,1),(0,0),(0,2),(0,3)):
        for t in range(12):
            if t or not good(to,0x45): reload(L,frm,to); tr+=1; log('load slot',frm+1,'jump, save on',to+1,'height %02X'%T.S(e,to)[0x3D4],'fine' if good(to,0x45) else 'again')
            if good(to,0x45): break
        else: return False
    return tr
if __name__=='__main__':
    L=T.Lab(open(sys.argv[1],'rb').read()[:0x2000],random.Random(int(sys.argv[3]))); L.tofs(); L.n=0; r=setup(L); print('saves made',r,'frames',L.n); open(sys.argv[2],'wb').write(bytes(L.e.bwram[:0x2000]))
