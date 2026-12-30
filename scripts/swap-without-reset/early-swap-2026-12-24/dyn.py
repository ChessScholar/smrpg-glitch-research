# where the set-flag-by-number scripts get their number: all writers of the source variable, US
import smrpg_events as E, smrpg_static as S
from paths import ROMS
rom=S.Rom(ROMS['US'])
def ops(i): return E.decode_event(rom,i)[2]
want={1553:(0x702A,0x702C,0x702E),3210:(0x7010,0x7012),3369:(0x7010,0x701C)}
for ev,vs in want.items():
    print('ev',ev,[('%06X'%o['off'],o['raw'][:12]) for o in ops(ev) if any(isinstance(w[0],int) and w[0] in vs for w in o['w'])])
print('writers of 702C:',sorted({(i,o['raw'][:12]) for i in range(4096) for o in ops(i) for w in o['w'] if w[0]==0x702C}))
o=ops(3369); print('3369 start',[x['raw'][:10] for x in o[:14]])
o=ops(3210); print('3210 start',[x['raw'][:10] for x in o[:12]])
for i in range(4096):
    for x in ops(i):
        if x['raw'][:2]=='d0' or x['raw'][:2]=='d1':
            t=int(x['raw'][4:6]+x['raw'][2:4],16)&0xFFF
            if t in (1331,1553): print('called: %d -> %d'%(i,t))
import struct
b=rom.b; hits=[]
for lv in range(510):
    p,q=struct.unpack_from('<HH',b,0x20E000+2*lv); i=0x200000+p+3; e=0x200000+q
    ent=struct.unpack_from('<H',b,0x200000+p+1)[0]&0xFFF
    if ent in (1331,1553): hits.append((lv,'entrance',ent))
    while i<e:
        v=b[i]|b[i+1]<<8
        if v&0xFFF in (1331,1553): hits.append((lv,'floor',v&0xFFF,b[i+2:i+5].hex()))
        i+=6 if v&0x8000 else 5
print('floor/entrance use:',hits)
