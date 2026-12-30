import sys,collections
from predict import *
b=read_state(S+'JP_050b1_1.st')[1][0x40:0x84]
t=ROM['JP'][TAB['JP']:TAB['JP']+256]
print('frame high byte -> offset:',[(h,'%02X'%t[h]) for h in range(16)])
print('low bytes whose offset lands in gear 64-81:',[(h,'%02X'%t[h]) for h in range(256) if 0x64<=t[h]<0x82]); print('items 82-9F:',[(h,'%02X'%t[h]) for h in range(256) if 0x82<=t[h]<0xA0]); print('key/coins A0-B4:',[(h,'%02X'%t[h]) for h in range(256) if 0xA0<=t[h]<=0xB4])
P9=[0,4,3,2,1,4,3,2,1]
for tag in ('JP',):
  for sv in ('012','016','020','026','035','050'):
    st='%s_%s.st'%(tag,sv); w=read_state(S+st)[0]
    print('==',st,'gear',w[0x1F864:0x1F882].hex(' '),'| items',w[0x1F882:0x1F8A0].hex(' '))
    seen=collections.OrderedDict()
    for fr in list(range(0,256))+[256*h for h in range(1,24)]:
        lv,c,end,ids,ch,lo=go(tag,st,P9,30,fr,b)
        k=(c if c<200 else 'big',end[:10],' '.join('%s:%02X>%02X'%(region(o),x,y) for o,x,y in ch)[:150])
        seen.setdefault(k,[]).append(fr)
    for k,v in seen.items(): print('  ',k,'frames',len(v),v[:8] if v[0]<256 else ['%d*256'%(x//256) for x in v[:8]], [x//256 for x in v if x>=256])
