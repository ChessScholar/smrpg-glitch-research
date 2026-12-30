# which warp-record words does the game itself set? battery RAM outside the save slots filled with 00 / 55 / FF, load the file, compare
from nav import *
srm=open(os.path.join(OUT,'t8_JP.srm'),'rb').read(); T=time.time(); e=emu('JP'); r={}
print('battery RAM size',hex(len(srm)))
for f in (0x00,0x55,0xFF):
    b=bytearray(srm); b[0x2000:]=bytes([f])*(len(b)-0x2000); ok=boot_checkpoint(e,bytes(b)); e.step('',60); r[f]=bytes(e.bwram[:0x8000]); print('%02X'%f,ok,'room %03X'%e.room(),party(e),round(time.time()-T),flush=True)
same=[r[0][i]==r[0x55][i]==r[0xFF][i] for i in range(0x8000)]
rng=[]; 
for i in range(0x2000,0x8000):
    if same[i]:
        if rng and rng[-1][1]==i-1: rng[-1][1]=i
        else: rng.append([i,i])
print('set by the game after a load:',[('%04X-%04X'%(0x4000+a,0x4000+b)) for a,b in rng if b-a>=3])
print('warp records with a word the game sets:',' '.join('%02X'%v for v in range(0x80,0x100) if same[0x2F69+24*(v&127)] and same[0x2F6A+24*(v&127)]))
print('AF word per fill',['%02X%02X'%(r[f][0x33D2],r[f][0x33D1]) for f in r])

pickle.dump([i for i in range(0x2000,0x8000) if not same[i]],open(os.path.join(OUT,'unset.pkl'),'wb')); print('unset bytes',sum(1 for i in range(0x2000,0x8000) if not same[i]))
