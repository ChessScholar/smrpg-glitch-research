import re,sys
from paths import ROMS
r=open(ROMS['JP'],'rb').read()
if len(r)%0x8000==0x200: r=r[0x200:]
N={0x8D:'STA',0x8E:'STX',0x8C:'STY',0x9C:'STZ',0xAD:'LDA',0xAE:'LDX',0xAC:'LDY',0x2C:'BIT',0xCD:'CMP',0xEE:'INC',0xCE:'DEC',0x0C:'TSB',0x1C:'TRB',0x0D:'ORA',0x2D:'AND',0x6D:'ADC',0xED:'SBC',0xEC:'CPX',0xCC:'CPY',0x9D:'STAx',0x99:'STAy',0xBD:'LDAx',0xB9:'LDAy'}
for a in sys.argv[1:]:
    a=int(a,16); out=[]
    for m in re.finditer(b'(?s)['+b''.join(re.escape(bytes([k])) for k in N)+b']'+re.escape(bytes([a&255,a>>8])),r[:0x50000]+bytes(0x40000)+r[0x90000:0xA0000]):
        out.append('%02X:%04X %s'%(0xC0+(m.start()>>16),m.start()&0xffff,N[r[m.start()]]))
    print('%04X'%a,out)
