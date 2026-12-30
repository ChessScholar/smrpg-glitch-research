"""fine.py ROOM ROUTE DIR [door] : every press moment of the 64-frame cycle, two cycles; camera by box height"""
from g import *
from collections import defaultdict
def f1(a):
    room,route,d,door=a; e=new(); s,src=base_save(room); o=BX[room]; enter(e,s,room)
    if door:
        q,bk=door
        for c in q:
            if not hold(e,room,c) and e.room()!=room: break
        r=back(e,room,q[-1])
        if not r: return a,'door fails',0
    for ch in route:
        if ch.islower(): e.step(ch.upper(),12); e.step('',5)
        elif not hold(e,room,ch): return a,'walk fails',0
    p=raw(e); S=e.save(); L=[]
    for w in range(0,128):
        e.load(S); e.step('',w); e.step(d,3); e.step(d+'B',4); r=None
        for i in range(75):
            e.step(d,1)
            if e.room()!=room: break
            if mode(e)!=0xC0: r=raw(e); break
        L.append((w,(r[2]-o['z']*16)&255,r[3]/16,r[4]/16) if r else (w,None,None,None))
    return a,p,L
if __name__=='__main__':
    J=[]
    for x in sys.argv[1:]:
        r,rt,d=x.split(',')[:3]; dr=x.split(',')[3].split(':') if x.count(',')>2 else None; J.append((int(r,16),rt,d,dr))
    with Pool(8) as P_:
        for a,p,L in P_.imap(f1,J):
            print('%03X %s+B(%s)'%a[:3],[v/16 for v in p] if not isinstance(p,str) else p)
            if not L: continue
            run=[]; 
            for w,z,x,y in L:
                if run and run[-1][2]==(x,y): run[-1][1]=w; run[-1][3].append(z)
                else: run.append([w,w,(x,y),[z]])
            print('   ','; '.join('%d-%d %s [%s]'%(r[0],r[1],'%g,%g'%r[2] if r[2][0] is not None else 'miss','%02X-%02X'%(min(r[3]),max(r[3])) if r[3][0] is not None else '') for r in run if r[1]-r[0]>=2 or r[0]<64)[:1100])
