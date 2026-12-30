# every bank C3 write to the main menu cursor 0928, entry count 091B, list 091C-0924
import sys
from paths import ROMS
t=sys.argv[1]; r=open(ROMS[t],'rb').read(); b=r[0x30000:0x40000]
N={0x8D:'STA',0x9C:'STZ',0xEE:'INC',0xCE:'DEC',0x8E:'STX',0x8C:'STY',0x9D:'STA,x',0x99:'STA,y',0x9E:'STZ,x'}
for a in list(range(0x91A,0x925))+[0x927,0x928]:
    h=['%04X %s'%(i,N[b[i]]) for i in range(0xFFFD) if b[i] in N and b[i+1]|b[i+2]<<8==a]
    if h: print(t,'%04X:'%a,', '.join(h))
i=-1
while (i:=b.find(b'\xBD\x1C\x09\x0A\xAA',i+1))>=0: print(t,'A-press dispatch at C3:%04X'%i, b[i:i+22].hex())
i=-1
while (i:=b.find(bytes.fromhex('0103020004ffffff'),i+1))>=0: print(t,'list seed C3:%04X'%i,b[i:i+9].hex())
