"""did anything write to the save slots (bank 40 0000-1FFF) between two states of the same run?"""
from lab import *
import sys
for t,ch in (('JP',['mix_JP_009_015.st','nB2.st','nB3.st','nB4.st','m2_JP_LA.st']),('US',['mix_US_009_015.st','USB2.st','USB3.st','USB4.st','m2_US_LA.st'])):
    e=emu(t); ref=None
    for f in ch+[x for x in sorted(os.listdir(OUT)) if x.startswith('jn_%s_mix'%t) and x.endswith('.st')]:
        p=os.path.join(OUT,f)
        if not os.path.exists(p): print(t,f,'missing'); continue
        e.load(pickle.load(open(p,'rb'))); b=bytes(e.bwram[:0x2000]); ref=ref or b
        print(t,f,'room',e.room(),'slot bytes changed',[hex(i) for i in range(0x2000) if b[i]!=ref[i]][:12])
