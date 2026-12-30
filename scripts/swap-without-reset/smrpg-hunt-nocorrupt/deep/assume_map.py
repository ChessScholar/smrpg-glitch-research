# world map: every stop, its link bits, and every script command that sets each bit (decoded) plus raw byte hits
from assume_lib import *
import re,collections
b=rom; o0=0x3EF830
W=lambda o:b[o]|b[o+1]<<8
setters=collections.defaultdict(set)
for i,ops in D.items():
    for o in ops:
        for a,bit,w,how,v in o['w']:
            if isinstance(a,int) and 0x7040<=a<=0x709F:
                if bit is not None and how=='set': setters[(a,bit)].add(i)
                elif bit is None: setters[(a,None)].add(i); (w==2) and setters[(a+1,None)].add(i)
def raw(a,bit):
    n=(a-0x7040)*8+bit; op=0xA0+(n>>8); pat=bytes([op,n&255]); return [m.start() for m in re.finditer(re.escape(pat),b[0x1E0000:0x220000])]
seen=set()
for n in range(56):
    o=o0+16*n; go=bool(b[o+3]&0x40); L=[]
    for k in range(4):
        v=W(o+8+2*k)
        if v!=0xFFFF:
            bt=((v&0x1FF)>>3)+0x7045; L.append(('%04X.%d'%(bt,v&7),b[o+9+2*k]>>1)); seen.add((bt,v&7))
    print(n,WN[n+9] if n+9<len(WN) else '?','GO %d/%d'%(b[o+6],b[o+7]) if go else 'ev%d'%(W(o+4)&0xFFF),L,b[o:o+8].hex())
print()
for a,bit in sorted(seen):
    s=setters.get((a,bit),()); w=setters.get((a,None),())
    print('%04X.%d'%(a,bit),'set by',{i:sorted(homes(i))[:4] for i in sorted(s)},'WORDS',sorted(w)[:8] if w else '', 'raw hits',len(raw(a,bit)))
