# buttons only, one emulator: World Map from the X menu after the hidden code (leaves $59 = 3) against the same without the code
from lab import *
e=emu('JP')
def P(b,h=2,w=14): e.step(b,h); e.step('',w)
SEQ=['D','U','R','L','E','S','E','S','B']
for n in (11,29):
    res=[]
    for code in (0,1):
        e.load(state('JP',n)); e.step('',10); r0=e.room(); e.step('X',3); e.step('',120)
        if code:
            for b in SEQ: e.step(b,3); e.step('',12)
            assert e.wram[0x9AA]==1
            for k in range(200):
                P('A',2,20)
                if e.wram[0x9AA]==0: break
            e.step('',120)
        v=e.wram[0x59]; cnt=e.wram[0x91B]; lst=list(e.wram[0x91C:0x91C+cnt]); g=0
        while lst[e.wram[0x928]]!=5 and g<12: P('D'); g+=1
        P('A',3,200); shot(e,'../out/map59_%d_%d.png'%(n,code)); m1=bytes(e.wram[0x9BD:0xA15]); mv=[]
        for b in 'UDLR': P(b,3,60); mv.append(bytes(e.wram[0x9E9:0x9ED]).hex())
        P('A',3,200); a=(e.wram[0xB],e.room()); P('B',3,200); P('B',3,200)
        res.append((v,m1,mv,a)); print('save',n,'code' if code else 'plain','$59 =',v,'after tutorial cursor steps',g,'module/room after pressing A on the map','%02X %03X'%a,'end module %02X room %03X'%(e.wram[0xB],e.room()),'start room %03X'%r0,'flags %02X'%e.bwram[0x3062])
    print('   map variables equal:',res[0][1]==res[1][1],[hex(0x9BD+i) for i in range(len(res[0][1])) if res[0][1][i]!=res[1][1][i]][:14],'moves equal:',res[0][2]==res[1][2])
