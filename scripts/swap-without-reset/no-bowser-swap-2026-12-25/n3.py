"""like n2, but fights are fought by pressing A, then the walk goes on. usage: n3.py TAG IN OUT cells... (x,y/x,y)"""
from nav import *
tag=sys.argv[1]; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,sys.argv[2]),'rb'))); e.step('',30); i=0
def fight():
    for t in range(20000):
        if not e.in_battle() and e.wram[0xB]==0xC0 and ev(e)==0 and e.iram[0x180]==1: return t
        e.step('A' if t%24<3 else '')
    return None
for a in sys.argv[4:]:
    c=[tuple(map(int,q.split(','))) for q in a.split('/')]; r0=e.room()
    for n in range(12):
        q=go(e,R,c,(),int(os.environ.get("UP","8")))
        if q.startswith('event') or q=='battle':
            for _ in range(200):
                e.step('')
                if e.in_battle() or e.room()!=r0: break
            if e.in_battle(): t=fight(); print('   fight over after',t,'room',e.room(),info(e)[0]['Mario'],info(e)[0]['Mallow'],flush=True); 
            else: settle2(e)
        if e.room()!=r0 or q in('arrived','no path') or q.startswith('stuck'): break
    e.step('',90); s=settle2(e); i+=1
    print('go',c,'->',q,'room',e.room(),e.pos(),'0B=%02X'%e.wram[0xB],'party',list(e.iram[0x33:0x33+e.iram[0x32]]),flush=True); shot(e,os.path.join(OUT,'n3_%d.png'%i)); pickle.dump(e.save(),open(os.path.join(OUT,sys.argv[3]),'wb'))
