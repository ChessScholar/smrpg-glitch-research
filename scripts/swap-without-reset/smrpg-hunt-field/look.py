import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from field import *
J=json.load(open(sys.argv[1])); print(J['state'],J['strong'],J['hit']); e=emu('JP'); st=J['state']; e.load(state('JP',int(st) if st.isdigit() else st))
def slots():
    for n in range(4):
        b=C.string_at(ptr(e.bwram,n*0x800),0x800); ck=(b[0x7FC]|b[0x7FD]<<8)==(sum(b[:0x7FC])&0xFFFF)^0xFFFF
        print('  slot',n+1,'ok' if ck else 'bad/empty','party',list(b[0x3C2:0x3C8]),'swap',b[0x452]>>2&1,'lv',b[0],'7045',hex(b[0x435]),'7081',hex(b[0x471]))
    print('  last used slot byte',hex(e.bwram[0x7FE]))
slots()
if J['strong']: strong(e)
f=0; last=None
for b,n in J['log']:
    for _ in range(n):
        e.step(b); f+=1
        k=(e.room(),hex(e.wram[0xB]),e.u16(e.iram,0x16E),e.bwram[0x3062]>>2&1,e.iram[0x32],bytes(e.iram[0x33:0x38]).hex(),hex(e.bwram[0x3081]),e.bwram[0x3040]&1)
        if k!=last: print(f,b,'room %d menu %s ev %d swap %d size %d ids %s 7081 %s lost %d'%k, 'HP',[e.u16(e.wram,S+20*c+1) for c in (0,4)]) if f>sum(x[1] for x in J['log'])-2600 else None; last=k
slots()
for i in range(400): e.step('',1)
print('after 400 more frames: room',e.room(),'swap',e.bwram[0x3062]>>2&1,'size',e.iram[0x32],bytes(e.iram[0x33:0x38]).hex())
