"""part B party (Bowser just joined) walks from Booster Tower back to the Moleville inn, buttons only. usage: back.py TAG"""
from nav import *
tag=sys.argv[1]; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,'jn_%s_m2_%s_LLA.st.st'%(tag,tag)),'rb'))); e.step('',30)
def leave():
    for d in ('DL','D','L','DR','R','U','UL','UR'):
        s=e.save()
        for k in range(150):
            e.step(d)
            if e.wram[0xB]==0xC3 or e.iram[0x115]: break
        e.step('',300)
        if e.wram[0xB]==0xC3: return d
        e.load(s)
xs=[(x['x'],x['y']) for x in R.exits(e.room()) if x['type']==1]; print('at',e.room(),e.pos(),'map exits',xs)
if xs:
    for up in (8,24,40):
        if path(R,e.room(),e.pos()[:2],xs,(),up): print(go(e,R,xs,(),up)); break
if e.wram[0xB]!=0xC3: print('leave',leave())
print('map',e.wram[0xB]==0xC3,'spot',e.wram[0x9E5])
for d in 'RRR': e.step(d,6); e.step('',200); print(d,e.wram[0x9E5])
e.step('A',3); e.step('',400); print('room',e.room(),e.pos()); shot(e,os.path.join(OUT,'back_%s_1.png'%tag))
pickle.dump(e.save(),open(os.path.join(OUT,'back_%s_town.st'%tag),'wb'))
