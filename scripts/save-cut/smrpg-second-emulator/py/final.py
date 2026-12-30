# One run from power-on in Snes9x: plain button list, one real Reset after N instructions of the frame after the A press. No save states, no memory edits.
# usage: final.py TAG N       N=0: no Reset at all
from hook import *
import pickle
tag,N=sys.argv[1],int(sys.argv[2]); W=open('out/run_%s.txt'%tag,'w'); P=lambda *a: (print(*a),print(*a,file=W))
btn=pickle.load(open('out/ready.st','rb'))[1]          # only the button list is used, not the state in the file
def off(s): v=(sum(s[:0x7FC])+s[0x7FC]+256*s[0x7FD]-0xFFFF)%65536; return v-65536 if v>32767 else v
def wr(s): return max([i+1 for i in range(0x7FE) if s[i]!=255],default=0)
e=new(); h=Hook(e); assert slot(e)==b'\xff'*2048
for b in btn: e.step(b,1)
cpu=h.findcpu(); assert len(cpu)==1; h.install(cpu[0][0],[t for t in h.tabs if t[1]==1536]); a,b2=h.cnt; BIG=2000000000; a.value=b2.value=BIG
P(tag,'power-on, frames',len(btn),'then A. slot 1 bytes before:',wr(slot(e))); e.step('A',1)
if N: a.value=N
e.step('',1); a.value=BIG; s=slot(e); P('stopped at line',h.vc(),'save bytes written %X'%wr(s),'sum off by',off(s),'party in SA-1 memory',e.iram[0x32])
if N: e.lib.retro_reset(); P('Reset. slot 1 the same after it:',slot(e)==s,'SA-1 memory cleared:',not any(e.iram),'room',e.room())
last=None; f0=e.frame; tr=[]
for i in range(900):
    x='' if i<330 or i>620 else ('S' if i%40<2 else ''); 
    if not N: break
    e.step(x,1); k='%d/%02X'%(e.room(),e.wram[0xB])
    if k!=last: tr.append('+%d %s'%(i+1,k)); last=k
P('after the Reset:',' '.join(tr)); png(e,'out/fs_%s.png'%tag); P('slot 1 unchanged at file select:',slot(e)[:0x7FE]==s[:0x7FE])
if N:
    for i in range(400):
        e.step('A' if i%30<2 else '',1)
        if e.room(): break
    e.step('',90); P('room after A on slot 1:',e.room(),'level',e.wram[0x1F800],'party',e.iram[0x32],'mode %02X'%e.wram[0xB]); png(e,'out/in_%s.png'%tag)
