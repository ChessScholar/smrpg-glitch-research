# volume of tile changes a script can queue in one frame (queue 7E:9000, data 7E:A000, records 7E:8000)
from tables_rooms import *
sys.path.insert(0,'../scripts')
def tmods(n):                      # C9:4E9F / C9:5022 record sizes
    s=D+u(D+u(D+0x38)+2*n); e=D+u(D+u(D+0x38)+2*n+2); out=[]
    while s<e:
        b0,b1,b2,b3=r[s:s+4]
        if b1&0x80:
            w=h=1; k=sum(2 if b2>>i&1 else 0 for i in(5,6,7)); both=b2&1; L=3; lay=b2>>5
        else:
            w=(b2&0x1f)+1; h=(b3&0x3f)+1; both=b3&0x80; lay=b2>>5; c=w*h; c+=(c+7)>>3; k=c*bin(lay).count('1'); L=4
        out.append((b0&0x7f,b1&0x7f,w,h,lay,bool(both),s)); s+=L+k*(2 if both else 1)
    return out,s==e
if __name__=='__main__':
    bad=[n for n in range(510) if not tmods(n)[1]]; print('parse errors',bad[:20],len(bad))
    tot=sum(len(tmods(n)[0]) for n in range(510)); print('tile mods in all rooms',tot,'(flag bits at 40:3DA0, 128 bits before 3DB0)')
    big=sorted(((w*h,n,i,w,h,lay) for n in range(510) for i,(x,y,w,h,lay,b,s) in enumerate(tmods(n)[0])),reverse=True)[:10]; print('largest (cells,room,mod,w,h,layers)',big)
    import os; os.chdir("../scripts"); import wm
    from wm import D as EV,homes
    from collections import defaultdict
    w2=lambda a:r[a]|r[a+1]<<8
    res=[]
    for e,ops in EV.items():
        run=[];best=(0,[])
        for o in ops:
            raw=bytes.fromhex(o['raw'])
            if o['op']==0x6A:
                room_=(raw[1]|raw[2]<<8)&0x1FF; k=(raw[2]>>1)&0x1F; m=tmods(room_)[0]
                if k<len(m):
                    x,y,w,h,lay,b,s=m[k]; c=0
                    if lay&1: c+=min(2*w,32)*min(2*h,28)*2
                    if lay&2: c+=min(2*w,32)*min(2*h,28)*2
                    if lay&4: c+=min(2*w,32)*min(2*h,28)*2
                    run.append((room_,k,c))
                    t=sum(z[2] for z in run)
                    if t>best[0]: best=(t,list(run))
                if raw[2]&0x40: run=[]
            elif o['op'] in(0xF0,0xF1,0x60,0x62,0x4A,0x49,0x68): run=[]
        if best[0]: res.append((best[0],len(best[1]),e,sorted(homes(e))[:3]))
    res.sort(reverse=True); print('most bytes queued without an obvious pause (room to 7E:C000 is 8192, to 7E:FFFF 24576)'); [print(x) for x in res[:12]]
    print('most mods in one run',sorted(((x[1],x[0],x[2],x[3]) for x in res),reverse=True)[:6])
