"""table.py CARD OUT [NEWSLOT] : the slow part, done ONCE per card. Loads slot NEWSLOT (0-3, default 1), holds Up, presses B on every frame
from 236 to 312 after A, saves without a Reset, keeps the whole save (0x7FE bytes) for each frame. One process, about a minute."""
import importlib,time,pickle; T=importlib.import_module('try'); from cam import *
def build(cf,ns=1,ks=range(236,313),tgs=(0,2,3),seed=2):
    card=open(cf,'rb').read()[:0x2000]; rng=random.Random(seed); L=T.Lab(card,rng); e=L.e; assert L.tofs() and L.pick(ns)
    e.step('A',4); e.step('',100); e.step('U',ks[0]-1-104); roll=e.save(); img={}; f0=0
    for n,k in enumerate(ks):
        e.load(roll); e.step('U',1); nxt=e.save(); e.load(roll); roll=nxt; tg=tgs[n%len(tgs)]; L.n=0; L.st('UB',5); ok=False
        for i in range(90):
            if mode(e)!=0xC0: ok=True; break
            if i==20 and raw(e)[2]==0: break
            L.st('U',1)
        if ok and L.saveask(tg):          # random waits in the menu, on purpose
            old=T.S(e,tg); L.st('A',4)
            for i in range(40):           # stop as soon as the whole save is there (was a fixed 200 frames)
                L.st('',5); x=T.S(e,tg)
                if x!=old and T.ok(x) and x[1:0x3C0]==T.S(e,ns)[1:0x3C0]: break
            assert T.ok(x) and x!=old,k; img[k]=x
        else: img[k]=None
        f0+=L.n
    return dict(card=card,ns=ns,img=img,frames=f0)
if __name__=='__main__':
    t=time.time(); a=sys.argv; D=build(a[1],int(a[3]) if len(a)>3 else 1); pickle.dump(D,open(a[2],'wb'))
    print('seconds %.1f'%(time.time()-t),'frames',D['frames']); print(' '.join('%d:%s'%(k,'--' if v is None else '%02X'%v[0x3D4]) for k,v in D['img'].items()))
    v=[x for x in D['img'].values() if x]; print('bytes that differ between the saves:',' '.join('%X'%i for i in range(0x7FE) if len({x[i] for x in v})>1))
