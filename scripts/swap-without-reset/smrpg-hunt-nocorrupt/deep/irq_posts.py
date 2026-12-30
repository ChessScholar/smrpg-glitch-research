# irq_posts.py: every byte match that writes the SA-1 mailbox ($3000), the vector block ($3004-$300F), $306E-$3077, $3098, $3060 or the CPU message registers
import sys,re
sys.path.insert(0,r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts')
from da import r
W={0x8D:'STA',0x8E:'STX',0x8C:'STY',0x9C:'STZ',0xEE:'INC',0xCE:'DEC',0x0C:'TSB',0x1C:'TRB',0x9D:'STA,x',0x99:'STA,y',0x9E:'STZ,x',0x8F:'STAl',0x9F:'STAl,x'}
T=[int(a,16) for a in sys.argv[1:]] or [0x3000]+list(range(0x3004,0x3010))+list(range(0x306E,0x3078))+[0x3098,0x3099,0x309A]
BK=[0,1,2,3,4,9,0x1D,0x3F]
for t in T:
    o=[]
    for b in BK:
        s=r[b<<16:(b+1)<<16]
        for m in re.finditer(re.escape(bytes([t&255,t>>8])),s):
            i=m.start()-1
            if i<0 or s[i] not in W: continue
            if s[i] in(0x8F,0x9F) and s[i+3] not in(0,0x80,0x3F): continue
            o.append('%02X:%04X %s [%s]'%(0xC0+b,i,W[s[i]],s[max(0,i-3):i].hex()))
    if o: print('%04X'%t,'; '.join(o))
