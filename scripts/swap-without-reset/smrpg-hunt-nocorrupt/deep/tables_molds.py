# how many hardware sprites one sprite picture (mold) puts in ONE draw group.
# C0:6CCC does INC on byte 40:3C81+2*group: low 6 bits = tile count, top 2 bits = layer. 64 tiles in one group -> count reads 0, layer bits change.
# a group with count 0 in C0:6DBB (do-while, DEC $78 16 bit) would loop 65536 times.
from tables_rooms import *
E5=0x250000
def hdr(s):                         # C0:9BEE
    a=u(E5+4*s+2)&0x3FF; q=E5+0x2000+3*a; base=u(q); bank=(r[q+2]-0xC0)<<16
    return bank,base,(u(bank+base+4)+base)&0xFFFF
def size0(b): return 7 if b&0xF0==0xF0 else 3+bin(b&0xF0).count('1')
def size1(b): return 11 if b&0xF0==0xF0 else 3+2*bin(b&0xF0).count('1')
def count(bank,base,y):             # C0:AC96
    n=0; g=0
    while g<400:
        g+=1; b=r[bank+(y&0xFFFF)]
        if b==0: return n
        if b&3==2: n+=b>>4 or 256; y+=5; continue
        n+=1; y+=size1(b) if b&3 else size0(b)
    return None
def molds(s):
    bank,base,mt=hdr(s); out=[]; lo=0x10000
    for i in range(r[bank+base+7]):   # header +7 = number of pictures
        p=(mt+2*i)&0xFFFF
        if p>=lo: break
        w=u(bank+p)
        if w in(0,0xFFFF): continue
        y=(base+(w&0x7FFF))&0xFFFF
        if y>mt: lo=min(lo,y)
        out.append((i,'grid' if w&0x8000 else 'list',4 if w&0x8000 else count(bank,base,y)))
    return out
if __name__=='__main__':
    L=[]
    for s in range(1024):
        try: m=molds(s)
        except IndexError: continue
        for i,k,c in m:
            if c is None or c>=24: L.append((c if c is not None else 9999,s,i))
    print('pictures with 24 or more tiles:',len(L)); print(sorted(L,reverse=True)[:60])
