# FORCED: party edited, door flag 704C.6 set and Mario put on the door trigger; party HP kept full in the Bundt fight. Question: does Peach join as 6th and does the scene end normally?
from fightlib import *
from mk import card,fix
from sv import load
import time; T=time.time()
s=bytearray(load(19)[1][:0x800]); s[0x3C2]=5; s[0x3C7]=2; r=Legs(card([fix(s)]),3); e=r.e; r.load(0); e.step('',40)
evn=lambda: e.u16(e.iram,0x16E); last=None
def note(k):
    global last
    w=(ev(e)!=0,evn(),e.room(),e.in_battle(),r.party(),'%02X'%e.bwram[0x304C])
    if w!=last: print('%5d'%k,w,e.pos(),'%.0fs'%(time.time()-T),flush=True); last=w
e.bwram[0x304C]=(e.bwram[0x304C]|0x40)&~0x20; x,y=ctr((21,14)); e.setpos(x,y,0)
for k in range(60):
    e.step('UR' if k%2 else 'R'); note(k)
    if e.room()!=153: break
for k in range(60000):
    if e.in_battle():
        for a in (0xFB80,0xFB00,0xFA80):
            if e.wram[a]&0x40==0: e.wram[a+0x11]=e.wram[a+0x13]; e.wram[a+0x12]=e.wram[a+0x14]
        if k%600==0: 
            for q in range(6): 
                h=e.u16(e.wram,0xFC11+0x80*q)
                if h>60 and e.wram[0xFC00+0x80*q]==0: e.wram[0xFC11+0x80*q]=60; e.wram[0xFC12+0x80*q]=0
    e.step('A' if k%24<2 else ''); note(k)
    if k%5000==0: shot(e,'../out/mar6_%d.png'%(k//5000))
    if r.party()[0]==6 and ev(e)==0 and e.iram[0x115]==0: break
    if time.time()-T>85: break
print('stop',k,e.room(),e.pos(),r.party()); shot(e,'../out/mar6.png'); pickle.dump(e.save(),open('../out/mar6.st','wb'))
