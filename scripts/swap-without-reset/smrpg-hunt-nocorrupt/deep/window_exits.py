# count the entries per room as C9:6CBC builds them (6 bytes each at 7F:F400) and bound the tile index into 7F:D200/E300
from window_dis import r
DD=0x1D0000
w=lambda a:r[a]|r[a+1]<<8
tabs=[]
for T in range(0,0xFFFE):
    a=DD+T
    if w(a) in (T+0x400,T+0x402,T+0x3FE,T+0x3FC,T+0x404) and all(w(a+2*i)<=w(a+2*i+2) for i in range(0,500)): tabs.append(T)
print([hex(t) for t in tabs])
for T in tabs:
    best=[]; bad=0
    for room in range(511):
        y=w(DD+T+2*room); e=w(DD+T+2*room+2)
        if y>=e: continue
        n=0
        while y<e:
            b1=r[DD+y+1]
            ln=1; byte=0
            if b1&0x80:
                byte=r[DD+y+ (5 if b1&0x40 else 8)]; ln=(byte&0x7F)+1
            n+=ln
            y+= (5 if b1&0x40 else 8)+(1 if b1&0x80 else 0)
        if y!=e: bad+=1
        best.append((n,room))
    best.sort(reverse=True)
    print(hex(T),'bad ends',bad,'max',best[:6],'list end %X'%(0xF400+6*best[0][0]) if best else '')
