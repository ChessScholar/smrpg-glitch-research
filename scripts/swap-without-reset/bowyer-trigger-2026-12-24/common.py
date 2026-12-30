import sys, os, pickle, time, random, subprocess, collections
import paths, lab
from lab import *
OKC={(16,40),(16,39),(17,40),(16,41)}; TRIG={(16,38),(15,39)}
D8=['U','UR','R','DR','D','DL','L','UL']
class Clock:
    def __init__(s,sec): s.t0=s.last=time.time(); s.sec=sec
    def ok(s):
        n=time.time()
        if n-s.last>10: s.last=n
        return n-s.t0<s.sec
def start(tag,slot):
    lab.CORE=os.path.join(paths.BASE,'snes9x_%d.dll'%slot); return lab.emu(tag)
def cell(x,y):          # nearest diamond: centre x*32+16*(row odd), row*8
    b=None
    for r in range(y//8-2,y//8+4):
        for c in range(x//32-1,x//32+3):
            m=abs(x-c*32-16*(r&1))/16+abs(y-r*8)/8
            if b is None or m<b[0]-1e-9: b=(m,(c,r))
    return b[1]
def look(e):            # 'room','event','ok','trig','OUT'
    if e.wram[0xB]==0xC3: return 'menu',None
    if e.room()!=232: return 'room',e.room()
    x,y,z=e.pos(); c=cell(x,y)
    if e.iram[0x16C]&15: return 'event',e.u16(e.iram,0x16E)&0xFFF
    return ('ok' if c in OKC else 'trig' if c in TRIG else 'OUT'),c
def load232(e,t): e.load(pickle.load(open(os.path.join(OUT,t+'_L232.st'),'rb')))
def free232(e,t):       # load, let the arrival script end, prove Mario is free and the trigger works
    load232(e,t); n=0
    while e.iram[0x16C]&15 and n<400: e.step('',1); n+=1
    e.step('',10); s=e.save(); p0=e.pos(); assert look(e)[0]=='ok',look(e)
    e.step('D',12); p1=e.pos(); assert p1!=p0,'not free'
    e.load(s); ev=None
    for f in range(90):
        e.step('U',1); k,v=look(e)
        if k=='event': ev=(v,f,e.pos()); break
    assert ev and ev[0]==2448,ev
    e.load(s); print('control: waited',n,'at',p0,cell(*p0[:2]),'| Down moves to',p1,'| Up fires',ev,'flags 706E %02X 7083 %02X party'%(e.ev(0x706E),e.ev(0x7083)),bytes(e.iram[0x32:0x36]).hex()); return s
