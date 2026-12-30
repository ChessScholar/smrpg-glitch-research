# FORCED, one emulator: Game Over with "never saved" (40:07FE = FF) while the Swap flag is on. What are the flag and party afterwards, through title and New Game?
from lab import *
import sys
e=emu('JP'); nm,mode=sys.argv[1],int(sys.argv[2])
s=pickle.load(open(os.path.join(STATES,nm+'.st'),'rb')); s=s if not isinstance(s,dict) else s.get('state',s)
e.load(s); e.step('',1); e.wram[0x17062]|=4
print(nm,'last slot byte 07FE = %02X'%e.bwram[0x7FE],'party',list(e.iram[0x32:0x38]))
if mode: e.bwram[0x7FE]=0xFF
last=None; f=0; n=0; over=False
while f<14000 and n<34:
    b=('A' if (f//6)%3 else 'T') if over else 'A'
    try: e.step(b,2)
    except Exception: e.step('A',2)
    e.step('',4); f+=6
    cur=('%02X'%e.wram[0xB],'%03X'%e.room(),'live %02X'%e.bwram[0x3062],'parked %02X'%e.wram[0x17062],'size',e.iram[0x32],bytes(e.iram[0x33:0x38]).hex(),'07FE %02X'%e.bwram[0x7FE],'res %02X'%(e.wram[0x17040]&1))
    if 'res 01' in cur: over=True
    if cur!=last: print(f,*cur); last=cur; n+=1
shot(e,'../out/govr_%d.png'%mode)
