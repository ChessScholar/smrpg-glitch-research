# every code reference in the program banks to the swap flag byte (40:3062 = field $7062), by raw byte search
import sys
from paths import ROMS
t=sys.argv[1]; r=open(ROMS[t],'rb').read()
def find(p):
    o=[];i=r.find(p)
    while i>=0:
        if i<0x100000 or 0x350000<=i<0x3B0000: o.append(i)
        i=r.find(p,i+1)
    return o
f=lambda L:['%02X:%04X'%(0xC0+(a>>16),a&0xffff) for a in L][:30]
print(t,'long 40:3062',f(find(b'\x62\x30\x40')))
print(t,'long 40:3061',f(find(b'\x61\x30\x40')))
for op,n in ((0xAD,'LDA'),(0x2D,'AND'),(0x2C,'BIT'),(0x0D,'ORA'),(0x8D,'STA'),(0x0C,'TSB'),(0x1C,'TRB'),(0x9C,'STZ'),(0xEE,'INC'),(0xCE,'DEC'),(0x99,'STA,y'),(0x9D,'STA,x')):
    for lo in (0x61,0x62):
        h=find(bytes((op,lo,0x70)))
        if h: print(t,n,'%02X70'%lo,f(h))
