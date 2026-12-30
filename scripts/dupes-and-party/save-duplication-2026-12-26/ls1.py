from f2x import *
from dump import P
for L in (0x60,0x56,0x54,0x1A1,0x1A2,0x1A3): print('%03X'%L,[('%03X'%x['dest'],x['type'],cell_center(x['x'],x['y'])) for x in R.exits(L)],[(f['event'],cell_center(f['x'],f['y'])) for f in R.fields(L)[2]][:8])
def start():
    d=bytearray(P[53][1]); s=P[9][1]; d[0x3C0]=0x60; d[0x3C1]=0; d[0x3C8:0x3F0]=s[0x3C8:0x3F0]
    d[0x82:0xA0]=bytes(d[0x82:0x95])+bytes([0x9E,0x9F])+b'\xff'*9; return cs(d)
if __name__=='__main__':
    print(P[53][0]); e=new(None); boot(e,[start()]); loadslot(e,0); e.step('',300); print(st(e),inf(e)); png(e,'ls0'); sv(e,'ls_0')
    for L in (0x56,0x54,0x1A1):
        if not to(e,L): png(e,'lsx'); break
        calm(e); print(st(e),'%.0fs'%(time.time()-T),flush=True); sv(e,'ls_%X'%L); png(e,'ls_%X'%L)
