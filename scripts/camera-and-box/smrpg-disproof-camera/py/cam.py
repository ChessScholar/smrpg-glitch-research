# Fresh player for the camera disproof. Reads memory only to act like eyes; never writes game or save memory.
from lab import *
import time,json,collections
D4='UDLR'; REV=dict(U='D',D='U',L='R',R='L')
class Fail(Exception): pass
class Q(P):
    def loadf(s,n,up=False):
        s.move(1,n); s.r('A',2); s.cur=n; q=0; lz=None
        for i in range(700):
            s.r('')
            if s.room() and s.mode()==0xC0 and s.thr()==0: q=q+1 if s.z()==lz else 0; lz=s.z()
            if q>=20 and i>150 and s.xy()!=(0,0): return
        raise Exception('load failed '+s.info())
    def field(s): return s.mode()==0xC0 and s.thr()==0 and s.room()!=0
    def xy(s): return s.u16(s.bwram,0x2000),s.u16(s.bwram,0x2002)
    def cam(s): return bytes(s.wram[0:0])
    def oz(s,k): return s.u16(s.bwram,0x2000+0x60*k+4)
    def findbox(s):       # the save box: bobs 118 units over 64 frames; nearest one
        st=s.save(); zs=[[s.oz(k) for k in range(1,28)]]
        for i in range(66): s.r(''); zs.append([s.oz(k) for k in range(1,28)])
        s.load(st); c=[]
        for k in range(1,28):
            v=[z[k-1] for z in zs]
            if 112<=max(v)-min(v)<=122 and max(abs(a-b) for a,b in zip(v,v[1:]))<=8:
                b=0x2000+0x60*k; c.append((abs(s.u16(s.bwram,b)-s.xy()[0])+abs(s.u16(s.bwram,b+2)-s.xy()[1]),k))
        if not c: raise Fail('nobox')
        s.bk=min(c)[1]; b=0x2000+0x60*s.bk; s.bx=(s.u16(s.bwram,b)/16,s.u16(s.bwram,b+2)/16); return c
    def waitf(s,mx=900):
        for i in range(mx):
            if s.field(): return
            s.r('')
        raise Fail('no control '+s.info())
    def wander(s,n):
        home=s.room()
        for _ in range(n):
            d=s.rn.choice(['U','D','L','R','UL','UR','DL','DR'])+('Y' if s.rn.random()<.4 else '')
            for i in range(s.j(10,110)):
                s.r(d)
                if s.in_battle(): raise Fail('wander battle')
                if s.room()!=home:
                    if s.room()==0: raise Fail('wander map')
                    s.waitf(); back=''.join(REV.get(c,c) for c in d if c!='Y'); r2=s.room()
                    for q in range(500):
                        s.r(back)
                        if s.room()!=r2: break
                    if s.room()!=home: raise Fail('wander lost')
                    s.waitf(); s.reent+=1; break
    def tobox(s):         # any way under the box, any jump
        for t in range(8):
            tx=s.bx[0]+s.j(-7,7); ty=s.bx[1]+s.j(12,22); lx=None; stuck=0
            for i in range(700):
                x,y=[v/16 for v in s.xy()]; d=''
                if abs(x-tx)>1.5: d+='R' if x<tx else 'L'
                if abs(y-ty)>1.5: d+='D' if y<ty else 'U'
                if not d: break
                stuck=stuck+1 if (x,y)==lx else 0; lx=(x,y)
                if stuck>20:
                    if abs(x-s.bx[0])<12 and 4<y-s.bx[1]<26 and t%2==0: break
                    s.r(s.rn.choice(D4),s.j(10,40)); stuck=0
                else: s.r(d)
                if s.in_battle() : raise Fail('approach battle')
            s.r('',s.j(0,30)); dd=s.rn.choice(['U','U','','L','R','D'])
            s.r(dd,s.j(0,3)); s.r(dd+'B',s.j(2,8))
            for i in range(60):
                if s.mode()!=0xC0: return
                s.r(dd if i<10 else '')
        raise Fail('cannot hit box at start')
    def leave(s):
        for i in range(300):
            if s.mode()==0xC3: break
            s.r('')
        s.r('',s.j(100,190)); 
        for t in range(4):
            s.r('B',s.j(2,6))
            for i in range(120):
                s.r('')
                if s.mode()==0xC0: s.waitf(); return
        raise Fail('menu exit')
    def hold(s,d,ex=None):       # hold until Mario stops, with an uneven extra time
        n=0; p=s.xy(); room=s.room()
        for i in range(900):
            s.r(d); q=s.xy(); n=n+1 if q==p else 0; p=q
            if s.in_battle(): raise Fail('battle')
            if s.room()!=room: raise Fail('left the room holding '+d)
            if n>=(8 if ex is None else ex): return
        raise Fail('never stops '+d)
    def out(s,d):
        r=s.room()
        for i in range(900):
            s.r(d)
            if s.room()!=r: s.r(d,s.j(0,12)); s.r('',s.j(0,20)); s.waitf(); s.r('',48); return
        raise Fail('no exit '+d)
    def gap(s,a,b,style):
        if style=='roll': s.r(''.join(set(a+b)),s.j(1,5))
        elif style=='gap': s.r('',s.j(1,30))
        elif style=='fast': s.r('',s.j(0,3))
    def routine(s,steps,jump,style,win=(-4,10),early=False):
        s.trace=[]; prev=''
        for k,st in enumerate(steps):
            if st[0]=='o': s.out(st[1]); prev=''; s.r('',s.j(0,40)); continue
            if st[0]=='t': s.r(st[1],s.j(3,9)); prev=st[1]; s.trace.append((st,)+s.xy()); continue
            if prev: s.gap(prev,st,style)
            s.hold(st,s.j(8,55)); s.trace.append((st,)+s.xy()); prev=st
        # jump: 'last shown direction'
        if jump!=prev:
            if early: s.gap(prev,jump,style); s.hold(jump,s.j(8,30))      # hold it, then wait for the box
        cur=jump if (early or jump==prev) else ''
        w=s.j(*win); p=s.oz(s.bk); n=0; zs=[]
        # learn the bob, then press w frames from the first frame of coming down
        while True:
            s.r(cur); q=s.oz(s.bk); zs.append(q); n+=1
            if n>66 and len(zs)>2:
                break
        top=max(zs)
        # phase: first frame below the top after the top
        i=next(i for i in range(1,len(zs)) if zs[i]<top and zs[i-1]==top); now=len(zs)-1
        t=i+64
        while t+w-1<=now: t+=64
        s.r(cur,t+w-1-now)
        s.jx=s.xy(); s.r(jump+'B',s.j(3,12)); 
        for i in range(90):
            if s.mode()!=0xC0: break
            s.r(jump)
        else: raise Fail('jump missed the box')
        for i in range(300):
            if s.mode()==0xC3: break
            s.r('')
        s.w=w
    def dosave(s,k=1):
        s.r('',s.j(165,200)); s.move(1,k); old=s.slot(k)
        s.r('A',2,40)
        if s.slot(k)==old: s.r('U',2,20+s.j(0,5)); s.r('A',2,60)
        n=s.slot(k)
        if n==old: raise Fail('save did not change the slot')
        return n
