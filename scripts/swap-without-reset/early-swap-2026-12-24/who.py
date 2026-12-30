# other users of the swap screen entry (6170 US / JP from the dispatch table), and rooms using the set-flag-by-number events
import struct, ctx
from paths import ROMS
for t,tab in (('US',0x1810),('JP',0x1862)):
    b=open(ROMS[t],'rb').read()[0x30000:0x40000]; w=lambda a:b[a]|b[a+1]<<8; T=[w(tab+2*i) for i in range(9)]; s=T[7]
    print(t,['%04X'%x for x in T],'swap',hex(s),'word/jump refs:',['%04X'%i for i in range(0xFFFE) if w(i)==s],'BRL/BRA in:',['%04X'%i for i in range(0xFFFD) if (b[i]==0x82 and (i+3+struct.unpack('<h',b[i+1:i+3])[0])&0xFFFF==s) or (b[i]==0x80 and (i+2+struct.unpack('b',b[i+1:i+2])[0])==s)])
b=ctx.rom.b; want={1553,3074,3085,3210,3318,3348,3369,3375}; out={}
for lv in range(510):
    p,q=struct.unpack_from('<HH',b,0x20E000+2*lv); i=0x200000+p+3; en=struct.unpack_from('<H',b,0x200000+p+1)[0]&0xFFF
    if en in want: out.setdefault(en,set()).add(lv)
    while i<0x200000+q:
        v=b[i]|b[i+1]<<8
        if v&0xFFF in want: out.setdefault(v&0xFFF,set()).add(lv)
        i+=6 if v&0x8000 else 5
print('rooms (fields only):',out)
