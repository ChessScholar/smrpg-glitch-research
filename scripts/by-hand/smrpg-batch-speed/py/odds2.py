"""odds2.py TABLE [LOGDIR] : exact odds from a table, no emulator. With LOGDIR (logs of try.py) it first replays every logged try by arithmetic and compares."""
import sys,pickle,math,glob,time
from collections import Counter,defaultdict
F=16.639; T7=29.26; PER=0.002566; MEAN=37.7; MID=246.5
ok=lambda x:(sum(x[:0x7FC])+x[0x7FC]+256*x[0x7FD])&0xFFFF==0xFFFF
Phi=lambda z:.5*math.erfc(-z/2**.5); G=lambda z:z*Phi(z)+math.exp(-z*z/2)/math.sqrt(2*math.pi)
def word(old,new,c,S2):
    """what a Reset after c new bytes leaves. same words as try.py"""
    if c<=0: return 'early'
    x=new[:c]+old[c:]
    if x==old: return 'early'
    if x[0]==255 or not ok(x): return 'empty'
    sw=x[0x452]&4
    if x==S2 or not sw: return 'late'
    return 'HIT' if x[0x3C2]==3 and 2 not in x[0x3C3:0x3C6] else 'other'
class Tab:
    def __init__(s,f):
        D=pickle.load(open(f,'rb')); c=D['card']; s.img=D['img']; s.sl=[c[i*0x800:i*0x800+0x7FE] for i in range(4)]; s.S2=s.sl[D['ns']]; s.first=min(k for k,v in s.img.items() if v)
    def new(s,k): return s.img.get(k) if k<=312 else s.img[249+(k-249)%64]
    def words(s,k,tg):
        """list of words for c = 0 to 0x7FE, fast: running sums"""
        old,new=s.sl[tg],s.new(k); out=[]
        for c in range(0x7FF):
            out.append(None)
        a=0; b=sum(old[:0x7FC])
        for c in range(0x7FF):
            if c and c<=0x7FC: a+=new[c-1]; b-=old[c-1]
            lo=(new if c>0x7FC else old)[0x7FC]; hi=(new if c>0x7FD else old)[0x7FD]
            out[c]='empty' if (a+b+lo+256*hi)&0xFFFF!=0xFFFF else word(old,new,c,s.S2)
        eq=next((c for c in range(0x7FE) if old[c]!=new[c]),0x7FE)
        for c in range(eq+1): out[c]='early'
        return out
    def near(s,k,tg):
        """words, plus NEAR when only the total is wrong and a known trade repairs it"""
        W=s.words(k,tg); old,new=s.sl[tg],s.new(k)
        for c in range(0x3C8,0x452):
            if W[c]!='empty': continue
            x=new[:c]+old[c:]; D=((sum(new[:1]+x[1:0x7FC])+x[0x7FC]+256*x[0x7FD])-0xFFFF+0x8000)%0x10000-0x8000
            if D in FIX and x[0x452]&4: W[c]='NEAR'
        return W
    def pk(s,sd):
        """chance of each B frame that counts, second and later tries for a press that came too early"""
        P=defaultdict(float); left=1.; c=MID
        for rep in range(4):
            for k in range(int(c-8*sd)-1,int(c+8*sd)+2):
                p=(Phi((k+1-c)/sd)-Phi((k-c)/sd))*left if sd else 0
                if k>=s.first: P[k]+=p
            left-=sum(P.values())-(1-left); c+=64
        return P
def pc(g):
    """chance of each number of new bytes. A-to-Reset is a bell curve, the wait inside the frame is even"""
    Q=lambda a:g/F*(G((a+F-MEAN)/g)-G((a-MEAN)/g)); q=[Q(T7+(c-0x3C7)*PER) for c in range(0x7FF)]
    return [q[1]]+[q[c+1]-q[c] for c in range(1,0x7FE)]+[1-q[0x7FE]]
LATE=16/805     # share of loads that take one frame longer (counted in 805 logged tries that can tell)
FIX={1,2,4,6,9,12,-192}     # totals off by this much have a known trade (OPS in round.py)
def mash(n=40000,seed=5):
    """B mashed from early on, as in rescue.py: which press is the first that counts"""
    import random; r=random.Random(seed); P=defaultdict(float)
    for i in range(n):
        f=r.randint(2,6)+r.randint(5,120)+1
        while f<241: f+=r.randint(2,5)+r.randint(3,6)
        P[f]+=1/n
    return P
def odds(t,g,sd,tgs=(0,2,3)):
    """sd = jump spread in frames, 0 = B mashed"""
    P=t.pk(sd) if sd else mash(); q=pc(g); R=Counter(); m=defaultdict(float); fold=lambda k:k if k<=312 else 249+(k-249)%64
    for k,p in P.items(): m[fold(k)]+=p*(1-LATE); m[fold(max(k-1,t.first))]+=p*LATE
    for k,p in m.items():
        if p<1e-9: continue
        for tg in tgs:
            for w,z in zip(CACHE.setdefault((id(t),k,tg),None) or CACHE.update({(id(t),k,tg):t.near(k,tg)}) or CACHE[id(t),k,tg],q): R[w]+=p*z/len(tgs)
    return R
CACHE={}
def win(a,b,g,mean):
    """chance that a Reset lands on a to b new bytes, own mean"""
    Q=lambda c:g/F*(G((T7+(c-0x3C7)*PER+F-mean)/g)-G((T7+(c-0x3C7)*PER-mean)/g)); return Q(b+1)-Q(a)
OFF=int(sys.argv[3]) if len(sys.argv)>3 else 0     # test of the check itself: shift every cut by this many bytes
def compare(t,d):
    n=bad=hb=0; C=Counter(); ex=[]; hits=0; W={}
    for f in glob.glob(d+'/g*.log'):
        for l in open(f):
            q=l.split()
            if len(q)<13 or not q[0].isdigit(): continue
            k,h,c,r,tg=int(q[3]),q[4],q[8],q[9],int(q[10])-1; c={'before':0,'pre':0,'after':0x7FE}.get(c) if c in('before','pre','after') else int(c,16); n+=1
            if t.new(k) is None: bad+=1; ex.append(l); continue
            kk=k if k<=312 else 249+(k-249)%64
            if (kk,tg) not in W: W[kk,tg]=t.words(kk,tg)
            w=W[kk,tg][min(max(c+OFF,0),0x7FE)]; C[r,w]+=1; hits+=r=='HIT'
            if w!=r: bad+=1; ex.append(l)
            if h!='00' and int(h,16)!=t.new(k)[0x3D4]: hb+=1; ex.append('height '+l)
    print('replayed %d logged tries by arithmetic: %d different results, %d different heights, %d hits in the log'%(n,bad,hb,hits)); print(' '.join('%s/%s:%d'%(a,b,v) for (a,b),v in C.items())); print(''.join(ex[:8]))
if __name__=='__main__':
    t0=time.time(); t=Tab(sys.argv[1])
    if len(sys.argv)>2: compare(t,sys.argv[2]); print('seconds %.2f'%(time.time()-t0)); t0=time.time()
    for g,sd in ((5,1),(10,1),(20,1),(10,1.5),(10,2),(5,0),(10,0),(20,0)):
        R=odds(t,g,sd); h,n=R['HIT'],R['NEAR']; p2=win(0xB1,0x3D4,g,35.6); q1=h+n
        print('spread %2g ms, jump %-10s one Reset: 1 in %5.1f   with near misses repaired: %.0f tries in all (%.0f first + %.1f second)'%(g,'%g frames'%sd if sd else 'mashed',1/h,3/(1-(1-q1)**3)+n/q1/p2,3/(1-(1-q1)**3),n/q1/p2),' '.join('%s %.1f%%'%(w,100*R[w]) for w in ('early','empty','late','NEAR')))
    print('seconds %.2f'%(time.time()-t0))
