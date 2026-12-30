"""Offline model of the EXP code after a normal win (US C2:8EB8 -> C2:DC76-DD83, JP the same code 0C/0D lower).
No emulator: works on byte copies of WRAM ($7E/$7F), I-RAM $3000-$37FF and the ROM tables."""
import re,glob,os,sys
sys.path.insert(0,'.')
from paths import ROMS
ROM={k:open(v,'rb').read() for k,v in ROMS.items()}
TAB={'US':0x2DD84,'JP':0x2DD77}
def read_state(f):
    d=open(f,'rb').read(); m=re.search(rb'FIL:0*32768:',d); w=re.search(rb'RAM:0*131072:',d)
    return bytearray(d[w.end():w.end()+0x20000]),bytearray(d[m.end()+0x3000:m.end()+0x3800])
s16=lambda v:v-0x10000 if v&0x8000 else v
def run(tag,wram,iram,exp,maxstep=200000):
    """returns (log of level ups, size used, stopped?)"""
    r=ROM[tag]; w=wram; i16=lambda b,a:b[a]|b[a+1]<<8
    def r7f(a):  # long 7F:F800+x with 24 bit carry into bank 80
        a=0x1F800+a
        return w[a] if a<0x20000 else 0
    def rd(a): return r7f(a)|r7f(a+1)<<8
    def wr(a,v):
        for k in (0,1):
            if 0x1F800+a+k<0x20000: w[0x1F800+a+k]=v>>(8*k)&255
    def p16(a,v): w[a]=v&255; w[a+1]=v>>8&255
    p16(0x810,0);p16(0x812,1);p16(0x832,exp)
    for a in range(0x820,0x82A,2): p16(a,0xFFFF)
    p16(0x830,iram[0x32])
    X=0;Y=0;ids=[]
    while True:
        id_=iram[0x33+Y]; ids.append(id_); p16(0x820+X,r[TAB[tag]+id_]); X+=2; Y+=1
        if s16((Y-i16(w,0x830))&0xFFFF)>=0: break
    for y in range(0,9,2):
        o=i16(w,0x820+y)
        if o!=0xFFFF: p16(0x810+y,rd(o)&255)
    base=r[0x3A000C]|r[0x3A000D]<<8; log=[]; e=0; steps=0; flags=0
    while True:
        o=i16(w,0x820+2*e)
        if o!=0xFFFF:
            gain=i16(w,0x832)
            if rd(o+0xE)&255==0x50: gain=gain*2&0xFFFF
            cur=rd(o+0xA)
            if s16((cur-0x270F)&0xFFFF)<0:
                v=(cur+gain)&0xFFFF
                if s16((v-0x270F)&0xFFFF)>=0: v=0x270F
                while True:
                    steps+=1
                    if steps>maxstep: return log,i16(w,0x830),'NEVER ENDS at entry %d offset %X'%(e,o),ids
                    y=((rd(o)&255)-1)*2&0xFFFF; q=0x3A0000+base+y; t=r[q]|r[q+1]<<8
                    if t==v or s16((t-v)&0xFFFF)<0:
                        a=0x811+2*e; p16(a,i16(w,a)+1&0xFFFF); wr(o,rd(o)+1&0xFFFF); flags=1
                        log.append((e,o,rd(o)&255))
                    else: break
                wr(o+0xA,v)
        e+=1
        if s16((e-i16(w,0x830))&0xFFFF)>=0: break
        if e>4000: return log,i16(w,0x830),'NEVER ENDS',ids
    return log,i16(w,0x830),'ends',ids
NAMES='Mario Peach Bowser Geno Mallow'.split()
if __name__=='__main__':
    for t in ROM:
        b=ROM[t][0x3A000C]|ROM[t][0x3A000D]<<8; print(t,'EXP table',hex(b),[ROM[t][0x3A0000+b+2*i]|ROM[t][0x3A0001+b+2*i]<<8 for i in range(-2,34)])
    # control: normal party, real numbers
    for f,tag in (('JP_020.st','JP'),('US_020.st','US')):
        w,i=read_state('../../smrpg-glitch-fuzzer/states/'+f); w0=bytes(w)
        print(f,'party',i[0x32],list(i[0x33:0x38]),'levels',[w[0x1F800+20*k] for k in range(5)],'exp',[w[0x1F80A+20*k]|w[0x1F80B+20*k]<<8 for k in range(5)])
        print('  control 50 EXP:',run(tag,w,i,50)[:3],[ (hex(a-0x1F800),w0[a],w[a]) for a in range(0x1F800,0x20000) if w[a]!=w0[a]])
