# sprite picture slots per room: simulate C0:8FA0 + C0:8EBC. address = 40:4000 + slot*40h, picture memory ends at 40:7FFF
from tables_rooms import *
from tables_flags import objs
from tables_sprites import NP,PT,EXTRA
def add(s,n): # C0:B830
    v=(s&0x0F)+n; return ((s&0xF0)+((v&0xF8)<<1)+(v&7))&0xFF
def sim(n):
    a,b,L,part=objs(n); p=r[PT+4*(part or 0):PT+4*(part or 0)+4]; b0=p[0]
    lin=(b0&0x60)>>3
    pop=None
    if b0&0x10:
        cnt=((b0&15)+1)*4; pop=(lin,cnt); lin+=cnt
    kinds=[]
    for v in p[1:]:
        k=v&7; kinds.append(k)
        if k in(0,1): lin+=(v&0x70)>>2
        elif k==2: lin+=4
    slot=((lin&0xF8)<<1)|(lin&7)
    d5=0x61 if (p[1]&7)==7 else 0x41
    out=[]
    packs=[]
    for v in p[1:]:
        k=v&7; packs.append([{0:3,1:1,7:0xFF}.get(k,k+6),0xFF if k in(0,1) else {2:0x5E,3:0x5F,4:0xC0}.get(k,0)])
    for t,g,o in L:
        base=((g[3]|g[4]<<8)>>2)&0x3FF; rec=base+(o[0]&7) if t==0 else base
        q=r[NP+7*rec:NP+7*rec+7]; s=(q[0]|q[1]<<8)&0x3FF
        if s==0x3FF: continue
        u=((q[1]>>3)&0x1C)
        x17=(q[3]&0x80)>>2
        hit=False
        if not x17&0x20:
            for pk in packs:
                if pk[0]>=0x0B: continue
                if pk[0]==0x0A:
                    if s in(0xC0,0xC1,0xC2,0xCA): hit=True;break
                    continue
                if pk[0]<8 and s in(0xC0,0xC1,0xC2,0xCA): continue
                if pk[1]==0xFF: pk[1]=s; hit=True; break
                if pk[1]==s or (pk[0]<8 and 0x52<=pk[1]<0x59 and 0x52<=s<0x59): hit=True; break
        if hit: continue
        while True:
            start=slot; end=add(slot,u+4)
            if u:
                lim=0x20 if d5==0x41 else 0x30
                if end>lim and start<lim: slot=lim; continue
            break
        out.append((start,u+4,s)); slot=end
    return out,slot,d5,pop
if __name__=='__main__':
    R=[]
    for n in range(511):
        o,e,d,pop=sim(n)
        wrap=any(b[0]<a[0] for a,b in zip(o,o[1:]))
        top=max([x[0] for x in o],default=0); R.append((top,n,d,wrap,len(o),e))
    print('highest first slot per room:')
    for t,n,d,wr,k,e in sorted(R,reverse=True)[:14]: print('%02X'%t,'addr 40:%04X'%(0x4000+t*0x40),'end slot %02X'%e,'base %02X'%d,'wrapped' if wr else '',k,n,nm(n)[:44])
    print('rooms that wrapped past slot FF',[x[1] for x in R if x[3]])
