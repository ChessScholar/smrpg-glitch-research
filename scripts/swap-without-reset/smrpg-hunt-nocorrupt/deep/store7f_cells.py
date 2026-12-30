# exact reach of C9:6CBC (exits) and C9:6DFA (event triggers): list 7F:F400 + 6n, cell marks 7F:D200 + X and 7F:E300 + X
# also C9:78BA/7812 style callers are NOT here. JP 1.0, ROM data only.
import sys; sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
from da import r
D=0x1D0000; E0=0x200000
def u(a): return r[a]|r[a+1]<<8
def width(n):                       # C0:1B7C: byte +0D of the layer record, bits 7-6
    from tables_rooms import room
    p,q=room(n); return {0:32,1:64}.get(r[q+13]>>6,128)
def cell(b2,b3,w):                  # C9:6F6F
    x=b2&0x7F; y=b3&0x7F; lo=x
    if y&1: lo=(x+(w>>1)+1)&0xFF
    return ((y>>1)*(w+1)+lo)&0xFFFF
def walk(start,cnt,down,w):         # C9:6DB1 / C9:6DC6
    c=start; out=[]
    for i in range(cnt):
        out.append(c); c=(c+(w>>1)+1)&0xFFFF if down else (c-(w>>1))&0xFFFF
    return out
def exits(n,w):                     # C9:6CBC
    b=D+u(D+0x34)+2*n; s,e=u(b),u(b+2); out=[]
    while s!=e:
        a=D+s; f=r[a+1]; big=f&0x80; typ=(f&0x40)<<1
        c84=1; c85=0
        if big: c85=r[a+5] if typ else r[a+8]; c84=(c85&0x7F)+1
        out.append((walk(cell(r[a+2],r[a+3],w),c84,c85&0x80,w)))
        s+=(1 if big else 0)+(5 if typ else 8)
    return out
def trigs(n,w):                     # C9:6DFA
    b=E0+0xE000+2*n; s,e=u(b),u(b+2); out=[]
    if s==e: return out
    s+=3
    while s!=e:
        a=E0+s; big=r[a+1]&0x80; c84=1; c85=0
        if big: c85=r[a+5]; c84=(c85&0x7F)+1
        out.append(walk(cell(r[a+2],r[a+3],w),c84,c85&0x80,w)); s+=(1 if big else 0)+5
    return out
if __name__=='__main__':
    from collections import Counter
    W=Counter(); hi=(0,);lo=(0xFFFF,);cn=[]
    for n in range(510):
        w=width(n); W[w]+=1
        try: L=exits(n,w)+trigs(n,w)
        except IndexError: print('walk ran off in room',n); continue
        cells=[c for l in L for c in l]; cn.append((len(cells),n))
        for c in cells: hi=max(hi,(c,n)); lo=min(lo,(c,n))
    cn.sort(reverse=True)
    print('widths',W); print('most cells',cn[:5],'list end 7F:%04X'%(0xF400+6*cn[0][0]-1))
    print('cell index lowest %04X (room %d) highest %04X (room %d)'%(lo[0],lo[1],hi[0],hi[1]))
    print('marks 7F:%04X-%04X and 7F:%04X-%04X'%(0xD200+lo[0],0xD200+hi[0],0xE300+lo[0],0xE300+hi[0]))
