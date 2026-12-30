# FORCED: start any battle pack by patching event 3126 in the emulator's ROM memory, watch the parked block 7F:5000-76EF every sampled frame.
from lab import *
import ctypes as C, random, sys, time, json
P0,P1=0x15000,0x176F0
def rom_of(e): return (C.c_ubyte*0x400000).from_address(C.addressof(e.iram)+0x5000)
def prep(e,s,pack,bg,strong,ev=None):
    e.load(s); R=e.R; p=0x200000+2*(3126-3072); off=0x200000+(R[p]|R[p+1]<<8)
    for i,b in enumerate(ev or (0x4A,pack&255,pack>>8,bg,0xFE)): R[off+i]=b
    for c in range(5):
        o=0x1F800+20*c; w=e.wram
        w[o]=30; w[o+1]=w[o+3]=0xE7; w[o+2]=w[o+4]=3; w[o+5]=60; w[o+6]=255 if strong else 20; w[o+7]=200; w[o+8]=255 if strong else 20; w[o+9]=200
        w[o+16]=w[o+17]=w[o+18]=255; w[o+19]=7
    e.wram[0x1F8B1]=e.wram[0x1F8B2]=99
    e.iram[0x32]=5
    for i,c in enumerate((0,1,2,3,4)): e.iram[0x33+i]=c
    e.setpos(960,920,0); e.step('',20); e.step('B',12)
    for k in range(400):
        if e.wram[0xB]==0xC2: return True
        e.step('',2)
    return False
def new():
    e=emu('JP'); e.R=rom_of(e); assert bytes(e.R[:16])==e._rom[:16]; return e
if __name__=='__main__':
    a,b,strong,lim=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); e=new(); s=state('JP',25); random.seed(a*7+strong)
    log=open('../out/packs_%d.txt'%strong,'a'); T=time.time(); tot=0
    for pack in range(a,b):
        if not prep(e,s,pack,4,strong): print(pack,'no fight',file=log,flush=True); continue
        e.step('',4); ref=bytes(e.wram[P0:P1]); f=0; ch={}; end='timeout'
        while f<lim:
            for bt in random.choice((['A','','A','','A'],['Y','','A','','A'],['Y','D','A','','A'],['Y','R','A','','A'],['Y','D','D','A','A'],['X','','A','','A'],['X','D','A','','A'],['B','','B'],['A'],['A'])):
                e.step(bt,2); e.step('',random.choice((4,8,12,20))); f+=14
                if e.wram[0xB]!=0xC2: break
                cur=bytes(e.wram[P0:P1])
                if cur!=ref:
                    for i in range(P1-P0):
                        if cur[i]!=ref[i]: ch.setdefault(i,(f,ref[i],cur[i]))
                    ref=cur
            if e.wram[0xB]!=0xC2: end='left %02X'%e.wram[0xB]; break
            if strong and f>700:      # FORCED: enemies to 1 HP so death and win scripts run
                for q in range(8):
                    o=0xFC11+0x80*q
                    if o<0x10000 and (e.wram[o]|e.wram[o+1]<<8)>1 and e.wram[o+2]|e.wram[o+3]<<8<0x4000: e.wram[o]=1; e.wram[o+1]=0
        tot+=f; odd={('%04X'%(0x5000+i)):v for i,v in ch.items() if i!=0x2040}
        print(pack,f,end,'live3062=%02X'%e.bwram[0x3062],'ODD %s'%list(odd.items())[:6] if odd else '',file=log,flush=True)
    print('DONE',a,b,strong,'frames',tot,'sec',round(time.time()-T),file=log,flush=True); print('frames',tot,'sec',round(time.time()-T))
