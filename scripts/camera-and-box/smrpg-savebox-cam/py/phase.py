"""when must B be pressed? finds the box's own height in memory, then lists for each press moment (frames after the box starts to come down) the camera"""
from g import *
def f(a):
    room,route,d,door=a; e=new(); s,src=base_save(room); enter(e,s,room)
    if door:
        for c in door[0]:
            if not hold(e,room,c) and e.room()!=room: break
        back(e,room,door[0][-1])
    for ch in route:
        if ch.islower(): e.step(ch.upper(),12); e.step('',5)
        else: hold(e,room,ch)
    S=e.save(); T=[]
    for t in range(140): T.append(bytes(e.bwram[0x2000:0x3000])); e.step('',1)
    best=None
    for o in range(0x40,0xFFE,2):
        v=[x[o]|x[o+1]<<8 for x in T]; r=max(v)-min(v)
        if 80<r<160 and v[0:60]==v[64:124]:
            c=[v[i]-v[i-1] for i in range(1,140)]
            if best is None: best=(o,v)
    if not best: return a,None,None
    o,v=best; hi=max(v[:64]); top=[i for i in range(1,130) if v[i]<hi and v[i-1]==hi][0]; L=[]
    for w in range(top-24,top+40,2):
        w0=w%64; e.load(S); e.step('',w0); e.step(d+'B',4); r=None
        for i in range(75):
            e.step(d,1)
            if mode(e)!=0xC0: r=raw(e); break
        L.append((w-top,r and (r[2]&255,r[3]/16,r[4]/16)))
    return a,(hex(o),min(v),hi),L
if __name__=='__main__':
    J=[(0x10,'ULDU','R',None),(0x4A,'DRURD','R',None),(0x1E5,'RUDU','U',None),(0x3E,'RUL','U',None),(0xE3,'DL','L',('RU','D')),(0x13D,'DLDUR','R',None),(0x12D,'RLUD','L',None),(0x151,'uLUR','R',('D','U'))]
    with Pool(8) as p:
        for a,b,L in p.imap(f,J):
            print('%03X %s+B(%s)'%a[:3],b)
            if L:
                run=[]
                for w,r in L:
                    k=r and r[1:]
                    if run and run[-1][2]==k: run[-1][1]=w; run[-1][3].append(r and '%02X'%r[0])
                    else: run.append([w,w,k,[r and '%02X'%r[0]]])
                print('    '+' ; '.join('%+d..%+d %s [%s]'%(r[0],r[1],'%g,%g'%r[2] if r[2] else 'miss',' '.join(str(x) for x in r[3])) for r in run))
