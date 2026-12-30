"""mkstart.py [rooms] : start points inside chosen rooms. From a plain save, one real door is given another target room in emulator ROM and Mario is put on it; the room change itself is the game's own.
FORCED: the trip is skipped and story progress is that of the save. ROM bytes are put back afterwards."""
from field import *
DOOR={2:(0x1D0000,76,b'\xcf\xa0\x8e\x33\x00\x02\x53\x20\x01',(464,405,0)),9:(0,95,b'\x55\x20\x89\xb0\x20\x07\x8e\x20',(288,381,0)),13:(0,288,b'\x18\xa1\x9a\x7c\x00\x1d\x17\x64\x81',(832,989,0))}
W=[(207,2,'cf80025320'),(68,9,'44800d1063'),(69,9,'4580096c40'),(72,9,'48801c1920'),(79,9,'4f80070a20'),(80,9,'50800628a0'),(85,9,'55800212e0'),(97,9,'618011dba1'),(98,13,'628011dba1'),(84,13,'5480142f61'),(55,13,'3780141ea0'),(125,13,'7d80004fe0'),(289,13,'2181081060'),(333,9,'4d81051440')]
def free(e):
    if e.in_battle() or e.iram[0x16C]&15: return False
    if controllable(e): return True
    s=e.save(); p=e.pos()
    for d in 'RLUD':
        e.load(s); e.step('B'+d,4); e.step(d,26); q=e.pos()
        if abs(q[0]-p[0])+abs(q[1]-p[1])>9: e.load(s); return True
    e.load(s); return False
def setpos(e,p):
    for k,v in enumerate(p): v=int(v)<<4; e.bwram[0x2000+2*k]=v&255; e.bwram[0x2001+2*k]=v>>8
if __name__=='__main__':
    e=emu('JP'); Rm=(C.c_ubyte*0x400000).from_address(C.addressof(e.iram)+0x5000); img=open(ROMS['JP'],'rb').read(); img=img[len(img)%1024:]
    for room,sv,raw in [q for q in W if len(sys.argv)<2 or str(q[0]) in sys.argv[1].split(',')]:
        _,src,rec,pt=DOOR[sv]; off=img.find(rec); assert off>0 and img.find(rec,off+1)<0,'door record not unique'
        t=bytes.fromhex(raw); new=bytes([t[0],(rec[1]&0xFE)|(t[1]&1),rec[2],rec[3],rec[4],t[2],t[3],t[4]]); ok=False
        for i,b in enumerate(new): Rm[off+i]=b
        e.load(state('JP',sv)); e.step('',5); 
        for d in ('','U','D','L','R','UR','DL','UL','DR'):
            e.load(state('JP',sv)); e.step('',5); setpos(e,pt)
            for k in range(8):
                e.step(d,8)
                if e.iram[0x16C] or e.room()!=src: break
            for k in range(20):
                if e.room()!=src: break
                e.step('',10)
            if e.room()!=src: break
        for i in range(len(new)): Rm[off+i]=rec[i]
        for k in range(40):
            if e.room()==room and k>4 and free(e): ok=True; break
            e.step('A' if k%2 else '',3); e.step('',22)
        e.step('',20) if ok else None; n=('../states/R%d_%03d'%(room,sv)) if ok else '../out/NO%d'%room
        pickle.dump(e.save(),open(n+'.st','wb')); shot(e,'../out/%s%d.png'%('R' if ok else 'NO',room))
        print(room,'save',sv,'ok' if ok else 'NO','room',e.room(),'pos',e.pos(),'party',list(e.iram[0x33:0x33+e.iram[0x32]]),'swap',e.bwram[0x3062]>>2&1,'threads %02X ev %d'%(e.iram[0x16C],e.u16(e.iram,0x16E)),flush=True)
