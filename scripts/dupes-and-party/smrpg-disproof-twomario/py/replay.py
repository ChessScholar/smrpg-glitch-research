# plays a written-down button list from power-on in a new process: buttons and console Resets only, no save states, no memory writes
import sys
from cut import *
sd=int(sys.argv[1]); t=pickle.load(open(H+'/st/r%d_end'%sd,'rb')); L=t[2]; want=t[0]
e=P(H+'/start/015.srm',0); e.save=None; e.load=None; e.get=None; f=0; hk=False; kinds={}
for b,n in L:
    if not hk and f>600: hook(e); hk=True
    if b=='RESET': e.lib.retro_reset(); kinds['Resets']=kinds.get('Resets',0)+1; continue
    if b=='CUT A': e.h.a.value=n; Emu.step(e,'A',1); e.h.a.value=BIG; e.h.b2.value=BIG; kinds['mid-save']=kinds.get('mid-save',0)+1; f+=1; continue
    assert set(b)<=set('BYESUDLRAXlr'),b
    Emu.step(e,b,n); f+=n
print(sd,'frames',f,kinds,'items',len(L),e.info(),'Mario',e.stat(0),'sum',off(e.slot(1)))
json=[e.slot(1),]; open(H+'/out/r%d_final.srm'%sd,'wb').write(bytes(e.bwram[:0x8000])); e.grab=True; Emu.step(e,'',1); sheet([e.last],H+'/out/r%d_replay.png'%sd,1)
