"""cam.py : save box camera lab. boxes, loading a room, holds in one direction until Mario stops, jump into the box"""
from fs import *
O,PR=pickle.load(open(os.path.join(H,'out','boxes.pkl'),'rb')); BX={o['room']:o for o in O}
sg=lambda v:v-65536 if v>32767 else v
def fixsum(d):
    d=bytearray(d); d[0x7FC]=d[0x7FD]=0; s=(0xFFFF-sum(d[:0x7FC]))&0xFFFF; d[0x7FC]=s&255; d[0x7FD]=s>>8; return d
def base_save(room):
    if room in PR: return srm(int(PR[room][0])),'preset %s'%PR[room][0]
    o=BX[room]; d=srm(int({0x21:'001',0x4A:'006',0x60:'009',0x84:'021',0x8D:'028',0xA4:'019',0x131:'022',0x13D:'028',0x148:'001',0x16E:'034',0x19E:'038'}.get(room,'047')))
    d[0x3C0]=room&255; d[0x3C1]=(d[0x3C1]&0xFE)|room>>8
    for a,v in ((0x3D0,o['x']*16),(0x3D2,(o['y']-3)*16),(0x3D4,(o['z']+245)*16)): d[a]=v&255; d[a+1]=v>>8
    for a in (0x3D8,0x3DA,0x3DC,0x3DE): v=(o['x']-128)*16&0xFFFF; d[a]=v&255; d[a+1]=v>>8
    for a in (0x3E0,0x3E2,0x3E4,0x3E6): v=(o['y']-o['z']-104)*16&0xFFFF; d[a]=v&255; d[a+1]=v>>8
    return fixsum(d),'edited'
def raw(e): f=lambda a:sg(e.u16(e.bwram,a)); return (f(0x2000),f(0x2002),f(0x2004),f(0x2120),f(0x2122))
def okay(e,room): return e.room()==room and mode(e)==0xC0 and not e.in_battle()
def enter(e,d,room):
    card(e,[d]); tofs(e); e.step('A',2)
    for i in range(60):
        e.step('',10)
        if i>20 and e.room()==room and mode(e)==0xC0 and controllable(e): return True
    return False
def hold(e,room,d,mx=420,run=''):
    """hold one direction until the position is the same for 10 frames"""
    p=raw(e); same=0
    for i in range(mx):
        e.step(d+run,1); q=raw(e)
        if not okay(e,room): return False
        same=same+1 if q==p else 0; p=q
        if same>=10: e.step('',3); return okay(e,room)
    return False
def jump(e,room,d,rng,mx=150,wait=True):
    """hold d and tap B by hand (uneven) until the save menu opens. returns the camera as it will be saved, or None"""
    i=0
    if wait: e.step('',rng.randint(0,64))
    while i<mx:
        a,b=rng.randint(3,6),rng.randint(4,9)
        for k,n in ((d+'B',a),(d,b)):
            for _ in range(n):
                e.step(k,1); i+=1
                if e.room()!=room or e.in_battle(): return None
                if mode(e)!=0xC0: return raw(e)[3:]
    return None
OPP=dict(U='D',D='U',L='R',R='L')
def settle(e,n=60):
    for i in range(n):
        e.step('',10)
        if mode(e)==0xC0 and not e.in_battle() and controllable(e): return True
    return False
def back(e,room,d):
    """Mario just left by holding d. walk back in. returns the direction that worked, else None"""
    if not settle(e): return None
    s=e.save()
    for k in (OPP[d],'U','D','L','R'):
        e.load(s)
        for i in range(26):
            e.step(k,5)
            if e.room()==room: return k if settle(e) else None
            if e.in_battle(): break
    return None
