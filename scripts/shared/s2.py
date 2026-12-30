"""s2.py ROOM.. : hold-until-Mario-stops routes to the save box, for three kinds of start:
L = file loaded at this box with any camera, D = coming in through a door, W = anywhere near the box.
Capital = hold until he stops, small letter = short tap (8 to 20 frames). Last step: stand at the box, hold that direction, press B once at 16 moments of the box's 64-frame cycle."""
from cam import *
import time,heapq
from collections import Counter
def camset(d,cx,cy):
    d=bytearray(d)
    for b0,v in ((0x3D8,cx),(0x3E0,cy)):
        old=d[b0:b0+2]
        for a in range(b0,b0+8,2):
            if d[a:a+2]==old or a<b0+6: q=int(v*16)&0xFFFF; d[a]=q&255; d[a+1]=q>>8
    return fixsum(d)
def lim(o,x,y):
    if o['lock']: a=o['lim']; return min(max(x,a[0]),a[2]),min(max(y,a[1]),a[3])
    return x,y
def runlen(L):
    n=len(L); i=min(range(n),key=lambda j:L[j][0]); a=b=0
    while b<n-1 and L[(i+b+1)%n][1:]==L[i][1:]: b+=1
    while a+b<n-1 and L[(i-a-1)%n][1:]==L[i][1:]: a+=1
    return (a+b+1,L[i][1:],L[i][0]&255)
def run(room,mode_,bud=38,depth=9,pre=None,wk=0):
    t0=time.time(); e=new(); d,src=base_save(room); o=BX[room]; bx,by,bz=o['x'],o['y'],o['z']; rng=random.Random(room*100+wk); ST={}; TR={}; SW={}; out=dict(room=room,mode=mode_,src=src,modes={})
    def add(): k=raw(e); ST.setdefault(k,e.save()); return k
    if not enter(e,d,room): out['err']='no load'; return out
    s0=e.save(); k0=add()
    def tr(k,d):
        if (k,d) in TR: return TR[k,d]
        if d.isupper(): e.load(ST[k]); r=(add(),) if hold(e,room,d) else None
        else:
            r=[]
            for n in (6,10,14,18):
                e.load(ST[k]); e.step(d.upper(),n); e.step('',6)
                if not okay(e,room): r=None; break
                r.append(add())
            r=r and tuple(r)
        TR[k,d]=r; return r
    def sweep(k,d):
        if (k,d) in SW: return SW[k,d]
        L=[]; miss=0
        for w in range(0,64,4):
            e.load(ST[k]); e.step('',w); e.step(d,3); e.step(d+'B',4); r=None
            for i in range(75):
                e.step(d,1)
                if e.room()!=room: break
                if mode(e)!=0xC0: r=raw(e); r=r if r[:2]==(bx*16,(by-3)*16) else None; break
            miss+=r is None
            if miss>6: L=None; break
            L.append((r[2],r[3]/16,r[4]/16) if r else (99999,None,None))
        SW[k,d]=L; return L
    def atbox(k,d):
        x,y,z=k[0]/16-bx,k[1]/16-by,k[2]/16-bz
        if abs(z)>10: return False
        return dict(U=abs(x)<16 and 0<y<22,D=abs(x)<16 and -30<y<=0,L=abs(y)<14 and 0<x<34,R=abs(y)<14 and -34<x<0)[d]
    def search(starts,bud,name):
        T=time.time(); st=tuple(sorted(set(starts))); seen={st}; pr_=lambda w,l: l+(rng.random()*2.5 if pre is not None else 0)+min(abs(k[0]/16-bx)+2*abs(k[1]/16-by-8) for k in w)/70; Q=[(len(st),0,0,'',st)]; res=[]; best=(99,'')
        while Q and time.time()-T<bud and len(res)<(14 if pre is None else 60):
            n,_,l,q,v=heapq.heappop(Q); 
            if n<best[0]: best=(n,q)
            for dd in 'URLD':
                if all(atbox(k,dd) for k in v) and n<=2:
                    s=[sweep(k,dd) for k in v]
                    if None in s: continue
                    if len(s)==2: s=[[x if x[1:]==y[1:] else (99999,None,None) for x,y in zip(*s)]]
                    r=runlen(s[0])
                    if r[1][0] is not None: res.append((q,dd,r,n,sorted({(k[0]/16,k[1]/16) for k in v}),s[0]))
            if l>=depth: continue
            for dd in 'ULRDulrd':
                if q and q[-1].upper()==dd.upper(): continue
                if dd.islower() and (n>1 or (q and q[-1].islower())): continue
                w=set()
                for k in v:
                    m=tr(k,dd)
                    if m is None: w=None; break
                    w|=set(m)
                if w is None: continue
                w=tuple(sorted(w))
                if w in seen or len(w)>12: continue
                seen.add(w); heapq.heappush(Q,(len(w),pr_(w,l+1),l+1,q+dd,w))
        res.sort(key=lambda r:(-min(r[2][0],7),len(r[0]))); out['modes'][name]=dict(n=len(st),best=best,res=res,sec=time.time()-T)
    if pre is not None:
        e.load(s0); k=k0
        for c in pre:
            if not hold(e,room,c): out['err']='prefix fails'; return out
        search([add()],bud-(time.time()-t0),'G'); out['holds']=len(TR); out['mode']='G%d'%wk; return out
    L=[k0] if mode_=='L' else []; c0=(k0[3]/16,k0[4]/16)
    for fx,fy in () if mode_!='L' else ((142,111),(114,123),(130,123),(118,112)):
        cx,cy=lim(o,bx-fx,by+10-bz-fy)
        if enter(e,camset(d,cx,cy),room): L.append(add())
    out['Lcams']=[(k[0]/16,k[1]/16,k[3]/16,k[4]/16) for k in L]
    if mode_=='L': search(L,bud-(time.time()-t0),'L')
    # D : door
    DR={}; Q=[('',k0)]; sn={k0}; T=time.time()
    while mode_=='D' and Q and time.time()-T<9 and len(DR)<2:
        q,k=Q.pop(0)
        for dd in 'DLRU':
            if q and q[-1]==dd: continue
            m=TR.get((k,dd))
            if m: m=m[0]
            else:
                e.load(ST[k])
                if hold(e,room,dd): m=add(); TR[k,dd]=(m,)
                else:
                    TR[k,dd]=None
                    if e.room()!=room and not e.in_battle():
                        ro=e.room()
                        if all(v[1]!=ro for v in DR.values()):
                            r=back(e,room,dd)
                            if r and okay(e,room): DR[add()]=(q+dd,ro,r)
                    continue
            if m not in sn and len(q)<4: sn.add(m); Q.append((q+dd,m))
    out['doors']=list(DR.values())
    for i,k in enumerate(DR): search([k],(bud-9)/len(DR),'D%d'%i)
    # W : anywhere near
    W=[]
    for t in range(60 if mode_=='W' else 0):
        if len(W)>=7: break
        e.load(s0); ok=True
        for _ in range(rng.randint(1,4)):
            e.step(rng.choice(['U','D','L','R','UL','UR','DL','DR']),rng.randint(6,45))
            if not okay(e,room): ok=False; break
        if not ok: continue
        e.step('',12); x,y,z=e.pos()
        if not okay(e,room) or abs(x-bx)>110 or abs(y-by-13)>90 or abs(z-bz)>2: continue
        k=add(); k in W or W.append(k)
    if mode_=='W': search(W,bud-(time.time()-t0),'W')
    out['sec']=time.time()-t0; out['holds']=len(TR); return out
def go1(r):
    try: return run(*r)
    except Exception as x: import traceback; return dict(room=r[0],mode=r[1],err=traceback.format_exc()[-400:])
def g1(a): 
    try: return run(*a)
    except Exception: import traceback; return dict(err=traceback.format_exc()[-300:])
if __name__=='__main__' and sys.argv[1]=='G':
    from multiprocessing import Pool
    # G room prefix room prefix ... : go on from the one spot the prefix leads to, several workers per room
    J=[(int(r,16),p) for r,p in zip(sys.argv[2::2],sys.argv[3::2])]; n=8//len(J); bud=int(os.environ.get('BUD','48'))
    with Pool(8) as p: RR=p.map(g1,[(r,'G',bud,8,pre,w) for r,pre in J for w in range(n)],1)
    for j,(r,pre) in enumerate(J):
        A={}; X=RR[j*n:j*n+n]; er=[x['err'] for x in X if 'err' in x]
        for x in X:
            if 'err' in x: continue
            for a in x['modes']['G']['res']: A.setdefault((a[0],a[1]),a)
        L=sorted(A.values(),key=lambda a:(-a[2][0],len(a[0]))); pickle.dump(L,open(os.path.join(H,'out','g_%03X_%s.pkl'%(r,pre)),'wb'))
        print('%03X after %s: holds %s results %d %s'%(r,pre,[x.get('holds') for x in X],len(L),er[:1]))
        for a in L[:9]: print('    %s+B(%s) %d/16 low%02X cam %g,%g at %s'%(pre+' '+a[0],a[1],a[2][0],a[2][2],a[2][1][0],a[2][1][1],a[4][0]))
elif __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:
        for r in p.imap_unordered(go1,[(int(x.split(':')[0],16),m,int(os.environ.get('BUD','38'))) for x in sys.argv[1:] for m in x.split(':')[1]]):
            pickle.dump(r,open(os.path.join(H,'out','t_%03X_%s.pkl'%(r['room'],r['mode'])),'wb'))
            if 'err' in r: print('%03X'%r['room'],r['err'],flush=True); continue
            print('%03X %s %s %.0fs holds %d doors %s'%(r['room'],r['mode'],r['src'],r['sec'],r['holds'],r['doors']))
            for m,v in r['modes'].items(): print('   %s starts %d best %s |'%(m,v['n'],v['best']),' ; '.join('%s+B(%s) %d/16 low%02X cam %g,%g n%d'%(a[0],a[1],a[2][0],a[2][2],a[2][1][0],a[2][1][1],a[3]) for a in v['res'][:7]))
            sys.stdout.flush()
