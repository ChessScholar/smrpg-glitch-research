# the game's unpacker C0:F782 / F7AC in Python, exact to the opcode handlers F7CB-FBCA. returns the bytes written (addresses count up from the start)
import sys; sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
from da import r
def ptr(bank,idx):                              # C0:F782-F7A8, carry is set in the SBC (CPX >= )
    x=(idx*2)&0xFFFF
    while True:
        b=(bank-0xC0)<<16; s=r[b]|r[b+1]<<8
        if x<s: return b,r[b+x]|r[b+x+1]<<8
        x-=s; bank+=1
def unpack(base,p,limit=0x20000):
    y=p+1; o={}; x=0
    def g(k): return r[base+((p-p)+k&0xFFFF)] if k<0x10000 else r[base+k]     # [$20],y carries into the next bank
    def W(a,v): o[a]=v&0xFF
    while x<limit:
        c=g(y); y+=1
        if c<0xF0:                              # F7CB literal, c+1 bytes
            n=c+1; odd=n&1; h=n>>1
            if odd: W(x,g(y)); x+=1; y+=1
            if odd and h==0: continue
            for _ in range(h): W(x,g(y)); W(x+1,g(y+1)); x+=2; y+=2
            continue
        k=c&15
        if k==15: return o,x,y
        if k==0:                                # F7F1
            v=g(y); hi=v>>4; n=(v&15)+1; h=n>>1
            if n&1: W(x,hi); x+=1
            for _ in range(h+1): W(x,hi);W(x+1,hi); x+=2
            y+=1
        elif k==1:                              # F821
            n=g(y); v=g(y+1); y+=2
            if n&1: W(x,v); x+=1
            W(x,v);W(x+1,v); x+=2
            for _ in range((n>>1)+1): W(x,v);W(x+1,v); x+=2
        elif k in(2,3):                         # F852, F881
            n=g(y); y+=1
            if k==2: v=g(y); a,b=v&15,v>>4; y+=1
            else: a,b=g(y),g(y+1); y+=2
            for _ in range(n+2): W(x,a);W(x+1,b); x+=2
        elif k==4:                              # F8A3
            n=g(y); a,b,c2=g(y+1),g(y+2),g(y+3); y+=4
            t=2+n
            for _ in range(t): W(x,a);W(x+1,b);W(x+2,c2); x+=3
        elif k==5:                              # F904
            n=g(y); a=g(y+1); y+=2
            for i in range(4): W(x,a);W(x+1,g(y)); y+=1; x+=2
            for i in range(n): W(x,a);W(x+1,g(y)); y+=1; x+=2
        elif k==6:                              # F956
            n=g(y); a,b=g(y+1),g(y+2); y+=3
            for i in range(3+n): W(x,a);W(x+1,b);W(x+2,g(y)); y+=1; x+=3
        elif k==7:                              # F9A9
            n=g(y); a,b,c2=g(y+1),g(y+2),g(y+3); y+=4
            for i in range(2+n): W(x,a);W(x+1,b);W(x+2,c2);W(x+3,g(y)); y+=1; x+=4
        elif k in(8,9,10):                      # FA04, FA36, FA68
            n=g(y); v=g(y+1); y+=2; d={8:1,9:-1}.get(k); m=4
            if k==10: d=g(y); y+=1; m=5
            for i in range(m+n): W(x,v); v=(v+d)&255; x+=1
        elif k==11:                             # FAAF
            n=g(y); v=g(y+1)|g(y+2)<<8; d=g(y+3); d=d-256 if d&128 else d; y+=4
            for i in range(n+3): W(x,v&255);W(x+1,v>>8); v=(v+d)&0xFFFF; x+=2
        elif k==12:                             # FAEF
            lo=g(y); b=g(y+1); y+=2; back=(b&15)<<8|lo; n=4+(b>>4); s=x-1-back
            for i in range(n): W(x,o.get(s,0)); x+=1; s+=1
        elif k==13:                             # FB4F
            back=g(y); n=g(y+1)+0x14; y+=2; s=x-1-back
            for i in range(n): W(x,o.get(s,0)); x+=1; s+=1
        elif k==14:                             # FB91
            v=g(y); y+=1; back=((v&0xF0)>>1)+8; n=2+(v&15)+1; s=x-back
            for i in range(n): W(x,o.get(s,0)); x+=1; s+=1
    return o,x,y
def data(bank,idx):
    b,p=ptr(bank,idx); o,x,y=unpack(b,p); return bytes(o.get(i,0) for i in range(max(o)+1)),x
