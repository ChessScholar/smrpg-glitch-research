# from the world map after the far exit: which spots can be walked to and entered? args: tag
import sys,pickle,os
from lab import *
t=sys.argv[1]; e=emu(t); e.load(pickle.load(open(os.path.join(OUT,t+'_step0_map.st'),'rb'))); s=e.save()
import json; LN=json.load(open('names.json'))['LevelNames']
def fl(): return '706E %02X 7066 %02X 7083 %02X party %s'%(e.ev(0x706E),e.ev(0x7066),e.ev(0x7083),bytes(e.iram[0x32:0x38]).hex())
# control: same map state with the path bit cleared
for name,clr in (('path set',0),('control, path cleared',1)):
    for seq in ('D','DL','DLL','DLLL','DLLLL'):
        e.load(s)
        if clr: e.bwram[0x306E]&=~0x10
        for d in seq: e.step(d,6); e.step('',110)
        shot(e,os.path.join(OUT,'%s_map_%d_%s.png'%(t,clr,seq)))
        e.step('A',3); e.step('',400)
        print(t,name,seq,'-> A -> room',e.room(),LN[e.room()][:34],'70DE',e.ev(0x70DE),e.pos(),fl(),flush=True)
