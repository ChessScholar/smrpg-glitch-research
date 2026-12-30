"""g.py ROOM [B=sec] [T] : 1) 8 workers map where Mario stops (position graph: hold a direction until he stops, with the path), 2) search on that map with
the camera calculated (it follows only when Mario leaves a band), from a loaded file, 3) real test of the best candidates in the emulator."""
from cam import *
from s2 import camset,lim,runlen
import time,heapq
from multiprocessing import Pool
def P(e): r=raw(e); return r[:3]
def trace_hold(e,room,d,mx=420):
    p=raw(e); same=0; tr=[(p[0],p[1]-p[2])]
    for i in range(mx):
        e.step(d,1); q=raw(e)
        if not okay(e,room): return None
        if q[:3]!=p[:3]: tr.append((q[0],q[1]-q[2]))
        same=same+1 if q==p else 0; p=q
        if same>=10: e.step('',3); return (q[:3],tr) if okay(e,room) else None
    return None
def explore(a):
    room,wk,bud,taps=a
    try:
        T=time.time(); e=new(); rng=random.Random(room*50+wk); d,src=base_save(room); o=BX[room]
        if not enter(e,d,room): return None,{}
        s0=e.save(); p0=P(e); ST={p0:s0}; E={}; H_=[(0,0,p0)]; c=0
        while H_ and time.time()-T<bud:
            _,l,p=heapq.heappop(H_); K=list('ULDR'); rng.shuffle(K)
            for k in K+(list('uldr') if taps else []):
                if k.isupper(): e.load(ST[p]); r=trace_hold(e,room,k); r=[r] if r else None
                else:
                    r=[]
                    for n in (6,10,14,18):
                        e.load(ST[p]); q=raw(e); tr=[(q[0],q[1]-q[2])]
                        for _ in range(n): e.step(k.upper(),1); q=raw(e); tr.append((q[0],q[1]-q[2]))
                        e.step('',5)
                        if not okay(e,room): r=None; break
                        q=raw(e); tr.append((q[0],q[1]-q[2])); r.append((q[:3],tr))
                E[p,k]=r
                for q,_t in r or []:
                    if q not in ST:
                        ST[q]=e.save() if len(r)==1 else None
                        if ST[q] is None:
                            # only the last tap state is live: walk again
                            n=(6,10,14,18)[[x[0] for x in r].index(q)]; e.load(ST[p]); e.step(k.upper(),n); e.step('',5); ST[q]=e.save()
                        c+=1; heapq.heappush(H_,(l+1+rng.random()*2+(abs(q[0]/16-o['x'])+2*abs(q[1]/16-o['y']-8))/80,l+1,q))
                if time.time()-T>bud: break
        return p0,E
    except Exception: import traceback; return 'ERR '+traceback.format_exc()[-300:],{}
A,B_,C_,D_=112*16,144*16,109*16,125*16
def cam_run(lk,lo,hi,tr):
    """lo, hi = (x,y) smallest and largest possible camera. clamp along the path"""
    for x,y in tr:
        a=[]
        for c in (lo,hi):
            cx=min(max(c[0],x-B_),x-A); cy=min(max(c[1],y-D_),y-C_)
            if lk: cx=min(max(cx,lk[0]*16),lk[2]*16); cy=min(max(cy,lk[1]*16),lk[3]*16)
            a.append((cx,cy))
        lo,hi=a
    return lo,hi
def atbox(o,k,d):
    x,y,z=k[0]/16-o['x'],k[1]/16-o['y'],k[2]/16-o['z']
    if abs(z)>10: return False
    return dict(U=abs(x)<16 and 0<y<50,D=abs(x)<16 and -50<y<=0,L=abs(y)<15 and 0<x<56,R=abs(y)<15 and -56<x<0)[d]
def offline(room,p0,E,depth=8,sec=14,tail=True):
    o=BX[room]; lk=o['lim'] if o['lock'] else None; T=time.time(); x,y=p0[0],p0[1]-p0[2]
    lo,hi=cam_run(lk,(x-B_,y-D_),(x-A,y-C_),[(x,y)]); st=((p0,lo,hi),); Q=[(0,0,'',st)]; seen={st}; R=[]
    while Q and time.time()-T<sec:
        c,l,q,v=heapq.heappop(Q)
        if len(v)==1 and v[0][1]==v[0][2]:
            p,cm,_=v[0]; cx,cy=cm[0]/16,cm[1]/16
            for d in 'ULRD':
                if atbox(o,p,d):
                    sx=max(o['x']-144-cx,cx-(o['x']-112),0); sy=max(cy-(o['y']-o['z']-107),0)
                    R.append((sx*2+sy*.6+len(q)*1.5+2*sum(ch.islower() for ch in q)+(3 if d in 'LR' else 0)+max(0,abs(p[0]/16-o['x'])-20)*.3,q,d,(cx,cy),(p[0]/16,p[1]/16),sx,sy))
        if l>=depth: continue
        for k in 'ULDRuldr':
            if q and q[-1].upper()==k.upper(): continue
            if k.islower() and (len(v)>1 or (q and q[-1].islower())): continue
            w=set()
            for p,a,b in v:
                r=E.get((p,k))
                if not r: w=None; break
                for q2,tr in r: w.add((q2,)+cam_run(lk,a,b,tr))
            if not w: continue
            w=tuple(sorted(w))
            if w in seen or len(w)>4: continue
            seen.add(w); heapq.heappush(Q,(l+1+(len(w)>1)*.5,l+1,q+k,w))
    R.sort(); return R,len(seen)
def sweep(e,room,d,s,step=4):
    L=[]; miss=0
    for w in range(0,64,step):
        e.load(s); e.step('',w); e.step(d,3); e.step(d+'B',4); r=None
        for i in range(75):
            e.step(d,1)
            if e.room()!=room: break
            if mode(e)!=0xC0: r=raw(e); r=r if r[:2]==(BX[room]['x']*16,(BX[room]['y']-3)*16) else None; break
        miss+=r is None
        if miss>6: return None
        L.append((r[2],r[3]/16,r[4]/16) if r else (99999,None,None))
    return L
def lowrun(L):
    """how many of the 16 moments in a row, around the lowest box, give the same camera"""
    n=len(L); i=min(range(n),key=lambda j:L[j][0]); a=b=0
    while b<n-1 and L[(i+b+1)%n][1:]==L[i][1:]: b+=1
    while a+b<n-1 and L[(i-a-1)%n][1:]==L[i][1:]: a+=1
    return (a+b+1,L[i][1:],L[i][0]&255)
def test(a):
    room,cand,bud=a; T=time.time(); e=new(); d,src=base_save(room); o=BX[room]; S=[]; out=[]
    for fx,fy in ((143,110),(113,124)):
        cx,cy=lim(o,o['x']-fx,o['y']+13-o['z']-fy)
        if enter(e,camset(d,cx,cy),room): S.append(e.save())
    for c in cand:
        if time.time()-T>bud: break
        en=[]; 
        for s in S:
            e.load(s); ok=True
            for ch in c[1]:
                if ch.islower(): e.step(ch.upper(),12); e.step('',5)
                elif not hold(e,room,ch): ok=False; break
            if ok: en.append((raw(e),e.save()))
        if len(en)<2: out.append((c,'walk fails')); continue
        if en[0][0][:2]+en[0][0][3:]!=en[1][0][:2]+en[1][0][3:]: out.append((c,'differs',en[0][0],en[1][0])); continue
        L=sweep(e,room,c[2],en[0][1])
        if L is None: out.append((c,'no hit')); continue
        out.append((c,'ok',lowrun(L),(en[0][0][3]/16,en[0][0][4]/16),L))
    return out
if __name__=='__main__':
    room=int(sys.argv[1],16); bud=30; 
    for x in sys.argv[2:]:
        if x[:2]=='B=': bud=int(x[2:])
    T=time.time(); fn=os.path.join(H,'out','pg_%03X.pkl'%room); E={}; p0=None
    if os.path.exists(fn): p0,E=pickle.load(open(fn,'rb'))
    with Pool(8) as p:
        if bud:
            for q,x in p.map(explore,[(room,w+(len(E)%97)*10,bud,w%2) for w in range(8)]):
                if isinstance(q,str): print(q); continue
                p0=p0 or q; E.update(x)
            pickle.dump((p0,E),open(fn,'wb'))
        R,n=offline(room,p0,E); print('%03X edges %d spots %d | states %d candidates %d (%.0fs)'%(room,len(E),len({k[0] for k in E}),n,len(R),time.time()-T))
        pick=[]; seen=set()
        for r in R:
            k=(r[4],r[3],r[2])
            if k in seen: continue
            seen.add(k); pick.append(r)
        pick=pick[:96]; O=[x for y in p.map(test,[(room,pick[i::8],16) for i in range(8)]) for x in y]
    C={}
    for x in O: C[x[1]]=C.get(x[1],0)+1
    good=sorted([x for x in O if x[1]=='ok'],key=lambda x:(-x[2][0],len(x[0][1]))); pickle.dump(good,open(os.path.join(H,'out','gg_%03X.pkl'%room),'wb'))
    print(C,'%.0fs'%(time.time()-T))
    for x in good[:12]: print('  %s+B(%s) %d/16 low%02X cam %g,%g | from (%g,%g) camera there %g,%g calc %g,%g'%(x[0][1],x[0][2],x[2][0],x[2][2],x[2][1][0],x[2][1][1],x[0][4][0],x[0][4][1],x[3][0],x[3][1],x[0][3][0],x[0][3][1]))
    for x in [x for x in O if x[1]=='differs'][:3]: print('  differs',x[0][1],x[2],x[3])
