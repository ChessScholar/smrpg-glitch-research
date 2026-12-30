# FORCED: parked-flag block S carries id 66h + 4 jump bytes; buttons do the swap; payload in the item bag
from sw import *
PAY=bytes.fromhex('78E220A9808F002100A9008F212100A91F8F222100A9008F2221008F2C2100A90F8F002100A9428F001E7E80FE')
def run(e,S=236,jmp=(0x5C,0x82,0xF8,0x7F),ident=0x66,ctl=False,png='t3',load=15,pay=True):
    e.load(state('JP',load)); e.bwram[0x3062]|=4; B=0xFA80+0x80*S; e.wram[0x1E00]=0
    if pay:
        for i,b in enumerate(PAY): e.wram[0x1F882+i]=b
    if not ctl:
        e.wram[B+1]=ident
        for i,v in enumerate(jmp): e.wram[B+(0x20 if ident==0x66 else 0x10)+i]=v
    openswap(e); k=sw(e,S); print('presses',k,'party',party(e),cpu(e),'block id',e.wram[0xFA80+0x101],bytes(e.wram[0xFA80+0x120:0xFA80+0x124]).hex())
    for n in range(4):
        e.step('B',2)
        for i in range(70):
            e.step('',1)
            if e.wram[0x1E00]==0x42: print('PAYLOAD RAN, frame',i,'after B',n+1,'vec',bytes(e.wram[8:16]).hex(' '),cpu(e)); e.step('',20); shot(e,OUT+'/%s_hit.png'%png); return True
        if e.wram[0xB]!=0xC3: break
    print('closed after B',n+1,bytes(e.wram[8:16]).hex(' '),cpu(e)); e.step('',60); shot(e,OUT+'/%s_end.png'%png); print('end',cpu(e),hex(e.wram[0xB]),info(e)[1],'control',controllable(e)); return False
if __name__=='__main__':
    e=emu('JP'); print('--- TEST'); run(e); print('--- CONTROL, block untouched'); run(e,ctl=True,png='t3c'); print('--- id only 04'); run(e,ident=4,png='t3d')
