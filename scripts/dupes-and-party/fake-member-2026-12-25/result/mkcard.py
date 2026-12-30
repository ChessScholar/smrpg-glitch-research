# saves 015 and 016 made with buttons at the Moleville inn block at different waits; join new[0:c]+old[c:] where the old checksum still holds (what the mid-save reset leaves)
from fm import *
t=sys.argv[1]; T=time.time(); e=emu(t); F={15:{},16:{}}
def valid(d): return d[0]!=0xFF and (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8)
for n in (15,16):
    for w in range(0,64,3):
        if time.time()-T>50: break
        e.load(state(t,n)); e.step('',w); m0=bytes(e.bwram[:0x2000])
        e.step('U',3)
        for i in range(40): e.step('U'+('B' if i<16 else ''))
        for i in range(150):
            e.step('')
            if e.wram[0xB]==0xC3: break
        else: continue
        e.step('',60)
        for k in range(5):
            e.step('A',2); e.step('',70); m1=bytes(e.bwram[:0x2000])
            if m1!=m0: break
        e.step('',30); m1=bytes(e.bwram[:0x2000]); s=next((i//0x800 for i in range(0x2000) if m1[i]!=m0[i]),None)
        if s is None: continue
        d=m1[s*0x800:s*0x800+0x7FE]
        if valid(d): F[n].setdefault(d[0x3D4],(w,s,d))
print(t,{n:{'%02X'%k:v[0] for k,v in F[n].items()} for n in F},round(time.time()-T),'s'); best=None
for a,(wn,sn,new) in F[15].items():
    for b,(wo,so,old) in F[16].items():
        cs=[c for c in range(0x3C8,0x453) if new[:c]!=old[:c] and sum(new[:c])==sum(old[:c])]
        if cs and (best is None or len(cs)>len(best[4])): best=(wn,wo,new,old,cs)
if not best: print('no pair'); raise SystemExit
wn,wo,new,old,cs=best; c=cs[len(cs)//2]; mix=new[:c]+old[c:]
print('015 wait',wn,'3D4 %02X'%new[0x3D4],'over 016 wait',wo,'3D4 %02X'%old[0x3D4],'cuts %X-%X n=%d'%(cs[0],cs[-1],len(cs)),'using %X'%c,'valid',valid(mix))
card=bytearray(e.bwram); 
for s in range(4): card[s*0x800:s*0x800+0x7FE]=mix
open(os.path.join(OUT,'card_%s.bin'%t),'wb').write(card)
q=boot_checkpoint(e,bytes(card)); e.step('',60); print('boots',q,'pos',e.pos(),'room %03X'%e.room(),'party',party(e),'swap flag',e.bwram[0x3062]>>2&1,'3041=%02X'%e.iram[0x41],'gear',inv(e)[100:130].hex()); pickle.dump(e.save(),open(os.path.join(OUT,'card_%s.st'%t),'wb'))
