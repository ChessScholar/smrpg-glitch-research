"""early party (008) leaves L67 by the map and comes back in, so both files start the walk at the same spot"""
from nav import *
tag=sys.argv[1]; R=rom(tag); e=emu(tag); e.load(state(tag,8)); e.step('',30); print('008 at',e.pos(),'coins',info(e)[1])
xs=[(x['x'],x['y']) for x in R.exits(67) if x['type']==1]; r=e.room(); q=None
for up in (8,24,40):
    if path(R,67,e.pos()[:2],xs,(),up): q=go(e,R,xs,(),up); break
print('walk out',q,e.pos(),'0B=%02X'%e.wram[0xB]); 
for d in ('DL','D','L','DR','R','U','UR','UL'):
    if e.wram[0xB]==0xC3 or e.iram[0x115]: break
    s=e.save()
    for k in range(60):
        e.step(d)
        if e.wram[0xB]==0xC3 or e.iram[0x115]: break
    else: e.load(s)
e.step('',300); print('map',e.wram[0xB]==0xC3,'spot',e.wram[0x9E5]); e.step('A',3); e.step('',400); print('back in room',e.room(),e.pos()); pickle.dump(e.save(),open(os.path.join(OUT,'t3_%s_67.st'%tag),'wb')); shot(e,os.path.join(OUT,'t3_67.png'))
