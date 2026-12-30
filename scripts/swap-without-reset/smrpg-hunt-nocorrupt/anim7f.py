# battle animation scripts: store commands whose target is bank 7F (type 2). Which addresses do they use, and do any hit the parked story flags (7F:6000-743F) or room table (7F:5000-5FFF)?
from da import r
import re, collections
w=lambda a:r[a]|r[a+1]<<8
i=0x20C43; print('loop',r[i:i+40].hex())
# find the opcode table: the words 2B47 and 2B70 must appear in it
for h in (0x2B47,0x2B70): print('%04X at'%h,['%04X'%m.start() for m in re.finditer(re.escape(bytes([h&255,h>>8])),r[0x20000:0x30000])])
tab=None
for m in re.finditer(re.escape(bytes([0x47,0x2B])),r[0x20000:0x30000]):
    a=0x20000+m.start()
    for op in range(0x18,0x40):
        base=a-2*op
        vals=[w(base+2*k) for k in range(0x60)]
        if all(0x0C00<=v<0x9000 for v in vals): tab=(base,op); break
    if tab: break
print('table',tab and '%05X'%tab[0],'opcode of 2B47:',tab and hex(tab[1]))
H=[w(tab[0]+2*k) for k in range(0x100)]
# which opcodes call the address routine 29A6 and then store through [$EA] or [$E0]?
wr=[]
for k,h in enumerate(H[:0xD0]):
    if not 0x0C00<=h<0x9000: continue
    b=r[0x20000+h:0x20000+h+0x48]; j=b.find(b'\x20\xA6\x29')
    if j>=0:
        e=b.find(b'\x4C\x43\x0C'); b=b[:e if e>0 else None]; wr.append((hex(k),'%04X'%h,'STORE' if b'\x87\xEA' in b else 'read'))
print(wr); ST=[int(x[0],16) for x in wr if x[2]=='STORE']
hits=collections.Counter(); ex={}
for lo,hi in ((0x20000,0x30000),(0x350000,0x360000),(0x3A0000,0x3B0000)):
    for a in range(lo,hi-4):
        if r[a] in ST and r[a+1]>>4==2:
            ad=w(a+2); hits[ad]+=1; ex.setdefault(ad,[]).append('%06X'%a)
print('type-7F store patterns',sum(hits.values())); print('repeated addresses:',[('%04X'%k,v,ex[k][:2]) for k,v in hits.most_common(14)])
print('patterns inside 5000-76EF:',[('%04X'%k,v,ex[k][:3]) for k,v in sorted(hits.items()) if 0x5000<=k<0x76F0])
