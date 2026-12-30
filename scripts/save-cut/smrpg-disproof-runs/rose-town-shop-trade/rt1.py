"""012/015 from Moleville inn to Rose Town, buttons only; then list exits on the way to room 95"""
from nav import *
k=sys.argv[1]; R=rom('JP'); e=emu('JP'); e.load(state('JP',int(k))); e.step('',30)
for r in (84,83,85,95): print(r,[(x.get('x'),x.get('y'),x.get('type'),x.get('dest',x.get('to'))) for x in R.exits(r)] , flush=True)
print(R.exits(83)[:2])
onmap=lambda: e.wram[0xB]==0xC3
def leave(ds=('DL','D','L','DR','R','U','UL','UR')):
    for d in ds:
        q=e.save()
        for j in range(200):
            e.step(d)
            if onmap() or e.iram[0x115]: break
        e.step('',300)
        if onmap(): return d
        e.load(q)
def mv(d):
    a=e.wram[0x9E5]
    for _ in range(3):
        e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 150)
        if e.wram[0x9E5]!=a or not onmap(): break
    return e.wram[0x9E5]
print('inn',e.room(),e.pos()); print(go(e,R,[(2,18)])); e.step('',90); print(e.room(),go(e,R,[(14,89)]),leave(),'spot',e.wram[0x9E5])
print([mv(d) for d in 'RAR']); e.step('A',3); e.step('',400); print('room',e.room(),e.pos())
pickle.dump(e.save(),open('../out/rt_%s.st'%k,'wb')); shot(e,'../out/rt_%s.png'%k)
