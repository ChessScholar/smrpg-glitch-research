from lab import *
e=emu('JP')
for i in range(54):
    try: e.load(state('JP',i))
    except Exception as x: print(i,x); continue
    print(i,'%03X'%e.room(),'09E4..F1',bytes(e.wram[0x9E4:0x9F2]).hex(' '),'DE %02X DF %02X'%(e.ev(0x70DE),e.ev(0x70DF)))
