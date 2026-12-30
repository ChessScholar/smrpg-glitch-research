# FORCED: edited party, patched ROM copy (event 630 jumps to the Peach scene 668), HP kept full. Does Peach join as number 6?
import paths, struct
R=bytearray(open(paths.ROMS['JP'],'rb').read()); p=struct.unpack_from('<H',R,0x1E0000+2*630)[0]; R[0x1E0000+p:0x1E0000+p+3]=bytes((0xD2,0x78,0x89)); P=paths.os.path.join(paths.OUT,'patched630.sfc'); open(P,'wb').write(R)
import lab; from fightlib import *
lab.ROMS['JP']=P
import time; T=time.time()
r=Legs(open('../out/5_end.bin','rb').read(),3); e=r.e; e.load(pickle.load(open('../out/mar6.st','rb'))); settle2(e,600)
evn=lambda: e.u16(e.iram,0x16E); last=None; n=0
def note(k):
    global last,n
    w=(ev(e)!=0,evn(),e.room(),e.in_battle(),r.party())
    if w!=last: print('%5d'%k,w,e.pos(),'%.0fs'%(time.time()-T),flush=True); last=w; n+=1
e.setpos(688-14,933+7,0); e.step('',6); e.step('UR',10); e.step('A',3); e.step('',8); note(0)
for k in range(60000):
    b=e.in_battle()
    if b:
        for a in (0xFB80,0xFB00,0xFA80):
            if e.wram[a]&0x40==0: e.wram[a+0x11]=e.wram[a+0x13]; e.wram[a+0x12]=e.wram[a+0x14]
        if k%300==0:
            for q in range(6):
                h=e.u16(e.wram,0xFC11+0x80*q)
                if h>80 and e.wram[0xFC00+0x80*q]==0: e.wram[0xFC11+0x80*q]=80; e.wram[0xFC12+0x80*q]=0
    e.step('A' if k%24<2 else ''); note(k)
    if k in (3000,9000,20000): shot(e,'../out/mar8_%d.png'%k)
    if r.party()[0]==6 and ev(e)==0 and e.iram[0x115]==0: break
    if time.time()-T>50 or n>60: break
print('stop',k,e.room(),e.pos(),r.party(),'enemies',[(e.wram[0xFC00+0x80*q],e.wram[0xFC01+0x80*q],e.u16(e.wram,0xFC11+0x80*q)) for q in range(4)]); shot(e,'../out/mar8.png'); pickle.dump(e.save(),open('../out/mar8.st','wb'))
