import os
from collections import Counter
P=r'C:/SMRPG/saves/'
D={f[:3]:open(P+f,'rb').read()[:0x800] for f in sorted(os.listdir(P))}
d=D['001']; print('BD-CF',d[0xBD:0xD0].hex()); print('D0-3BF',Counter(d[0xD0:0x3C0]).most_common(8)); 
print({k for c in range(0xD0,0x3C0) if len({x[c] for x in D.values()})>1 for k in [hex(c)]})
print('BD-CF varied', [hex(c) for c in range(0xBD,0xD0) if len({x[c] for x in D.values()})>1])
w=lambda d,a:d[a]|d[a+1]<<8
for n,d in list(D.items()):
    t=lambda c:(-(sum(d[:c])+255*(0x7FC-c))+32768)%65536-32768
    fg=d[0x64:0x82].count(255); fi=d[0x82:0xA0].count(255); fk=d[0xA0:0xAF].count(255)
    print(n,'lv',d[0],'need 3D6 %6d 3E8 %6d 452 %6d'%(t(0x3D6),t(0x3E8),t(0x452)),'free gear',fg,'items',fi,'key',fk,'most down',-(240*fg+159*fi),'most up',sum(255-x for x in d[0x64:0xA0]),'coins',w(d,0xAF))
