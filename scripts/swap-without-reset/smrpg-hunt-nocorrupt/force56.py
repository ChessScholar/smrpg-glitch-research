# FORCED: does an object command aimed at object number 56 (38 hex) really write the Swap byte 40:3062? event patched in emulator ROM memory; control = number 0x15
from packs import *
part=int(sys.argv[1]); e=new(); s=state('JP',25); T=time.time()
for num in ((0x38,0x15),(0x37,0x36))[part]:
    for pad in (0,1,2,3,4,5,6,7):
        # a8 08 NN : 70A8 = NN ; pad x 9b(nop-like: f0 00 pause 1) ; 10 01 00 : object @70A8, queue of 1 byte ; fe
        ev=(0xA8,0x08,num)+(0xF0,0x00)*pad+(0x10,0x01,0x00,0xF0,0x20,0xFE)
        e.load(s); R=e.R; p=0x200000+2*(3126-3072); off=0x200000+(R[p]|R[p+1]<<8)
        for i,b in enumerate(ev): R[off+i]=b
        e.bwram[0x3062]&=0xFB; before=bytes(e.bwram[0x2F00:0x30A0]); e.setpos(960,920,0); e.step('',20); e.step('B',12); hit=[]
        for k in range(60):
            e.step('',1); now=bytes(e.bwram[0x2F00:0x30A0])
            if now[0x162]!=before[0x162]: hit.append((k,'%02X>%02X'%(before[0x162],now[0x162]))); before=now
        now=bytes(e.bwram[0x3040:0x3070])
        print('object %02X pad %d expected end byte %02X | 7062 changes %s Swap bit %d | 7049 %02X 7050-51 %02X %02X 7056-57 %02X %02X'%(num,pad,(off+len(ev)-3)&0xFF,hit[:3],e.bwram[0x3062]>>2&1,now[9],now[0x10],now[0x11],now[0x16],now[0x17]))
