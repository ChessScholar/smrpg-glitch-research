"""buf.py ROOM OUTDIR BACKDIR SRM : is a B press during the door fade stored? hold BACKDIR through the door, press B k frames after the walk to the door starts"""
from cam import *
room=int(sys.argv[1],16); out,bk=sys.argv[2],sys.argv[3]; e=new()
d=srm(int(sys.argv[4])) if len(sys.argv)>4 else base_save(room)[0]
print('enter',enter(e,d,room),e.pos(),'box',BX[room])
for c in out:
    for i in range(400):
        e.step(c,1)
        if e.room()!=room: break
print('out room %X'%e.room(),settle(e),e.pos()); e.step('',30); S=e.save()
# timeline with bk held
seq=[];p=None
for i in range(260):
    e.step(bk,1); q=(e.room(),mode(e),e.iram[0x113],controllable(e),raw(e)[2]);
    if q!=p: seq.append((i,'%X %02X %02X %s z%d'%q+' xy %.1f %.1f'%(raw(e)[0]/16,raw(e)[1]/16))); p=q
print(*seq[:40],sep='\n')
print('--- B press test')
o=BX[room]; za,hi=boxz(e,room) if 0 else (None,None)
import itertools
KD=(sys.argv[5] if len(sys.argv)>5 else 'UL,ULY,U').split(',')
def run(k,dirs,hl=3,trace=False):
    """hold bk until the room changes, then dirs; B on frames k..k+hl-1 counted from the room change"""
    e.load(S)
    for i in range(200):
        e.step(bk,1)
        if e.room()==room: break
    z0=0; js=None; T=[]
    for i in range(1,200):
        e.step(dirs+('B' if k<=i<k+hl else ''),1); r=raw(e); T.append((r[0]/16,r[1]/16,r[2],mode(e)))
        if js is None and r[2]>0: js=(i,r[0]/16,r[1]/16)
        if mode(e)!=0xC0: return js,i,r[2],(r[3]/16,r[4]/16),T
    return js,None,max(t[2] for t in T),None,T
for dirs in KD:
    print('hold',dirs)
    for k in range(20,75,1):
        j=run(k,dirs); print('  B@%d jump %s menu@%s z %s cam %s'%(k,j[0],j[1],hex(j[2]),j[3]))
