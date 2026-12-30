from live import *
LATE=('Volcano','Nimbus','Factory','Bean Valley','Monstro',"Land's End",'Seaside','CREDITS','Belome Temple','Sunken','Keep','Sea,','Star Hill','Culex','Marrymore','Booster Hill','Casino','Smithy','during','INTRO','Debug','Booster Tower, F')
FLAGS=D[0x6C][3]; TABLE=D[0x6C][4]
s0=int.from_bytes(bytes(FLAGS[a-0x2D20] for a in (0x3081,0x30A0,0x30A1,0x30A2,0x30A3)),'little')
dist={r:0 for r in D}; q=list(D)
while q:
    l=q.pop(0)
    for x in acc.R.exits(l):
        d=x['dest']
        if x['type']==0 and d<510 and d not in dist and not any(w in L[d] for w in LATE): dist[d]=dist[l]+1; q.append(d)
host={}
for r,d in dist.items():
    for ev,how in acc.hosts(r).items():
        key=(d+(0 if how=='entry' else 1),r,how)
        if ev not in host or key<host[ev]: host[ev]=key
EV={}
for ev in host:
    c=[x for x in live(ev,FLAGS) if x[3]]          # only commands that run whatever the unreadable tests say
    if c: EV[ev]=c
import glob
EARLY=pickle.load(open('../../out/early.pkl','rb'))[2]
for r in EARLY:
    dist.setdefault(r,9)
    for ev,how in acc.hosts(r).items():
        key=(dist[r]+(0 if how=='entry' else 1),r,how)
        if ev not in host or key<host[ev]: host[ev]=key
for f in glob.glob('../../out/rooms_JP_*.pkl'):
    for r,x in pickle.load(open(f,'rb')).items():
        a=x[0]
        if a in EARLY and a not in D and a not in (0x45,0x46,0x47): D[a]=(None,None,x[1],FLAGS,TABLE); dist.setdefault(a,9)
for ev in host:
    c=live(ev,FLAGS)
    if c: EV.setdefault(ev,c)
print('wide: events',len(EV),'source rooms',len(D))
print('rooms',len(dist),'events that can run object commands',len(EV),'start',s0.to_bytes(5,'little').hex())
ADDR=(0x3081,0x30A0,0x30A1,0x30A2,0x30A3); POS={(a-0x2D20)*8+b:i*8+b for i,a in enumerate(ADDR) for b in range(8)}
SRC=[s for s in range(3,256) if not(171<=s<=202) and not(243<=s<=248)]
word=lambda b,k:b[k]|b[k+1]<<8
moves={}
for R,(l,p,w,fl,tb) in D.items():
    for s in SRC:
        blk=w[0x80*s:0x80*s+0x80]
        for ev,cmds in EV.items():
            for c in {x[0]//64 for x in cmds}:
                a=b=0
                for rm,o,st,_ in cmds:
                    if rm//64!=c: continue
                    n=word(blk,2*(rm%64))+o
                    if n in POS:
                        bit=1<<POS[n]
                        if st: a|=bit; b&=~bit
                        else: b|=bit; a&=~bit
                if a|b:
                    cost=host[ev][0]*10+dist.get(R,9)+(0 if l is not None else 100)+(0 if all(x[3] for x in cmds) else 30)
                    if (a,b) not in moves or cost<moves[a,b][0]: moves[a,b]=(cost,R,s,171+c,ev)
M=[(a,b,v) for (a,b),v in moves.items()]; M.sort(key=lambda m:m[2][0])
W=pickle.load(open('../../out/writes.pkl','rb'))
for (a0,bit,wd),lst in W.items():
    if a0 in (0x7081,) and bit is not None:
        for ev,raw,how,val in lst:
            if ev in host and str(how) in ('set','clr'):
                q=1<<bit; k=(q,0) if how=='set' else (0,q)
                M.append(k+((host[ev][0]*10+50,None,None,None,ev),))
print('different moves',len(M))
def spec(id=0x66,op=None,lo=None,hi=None):
    m=v=0
    for i,x in enumerate((id,op,lo,hi)):
        if x is not None:
            k,y=x if isinstance(x,tuple) else (255,x); m|=k<<8*i; v|=y<<8*i
    return m,v
G={}
for n,op in (('JSR',0x20),('JMP',0x4C)):
    G[n+' pads 4218']=spec(op=op,lo=0x18,hi=0x42); G[n+' pads 421A']=spec(op=op,lo=0x1A,hi=0x42); G[n+' pads 4219']=spec(op=op,lo=0x19,hi=0x42)
    G[n+' I-RAM 30xx']=spec(op=op,hi=(0xF8,0x30)); G[n+' BW 6xxx']=spec(op=op,hi=(0xE0,0x60)); G[n+' low RAM']=spec(op=op,hi=(0xE0,0))
def play(s,order):
    for i in order: a,b,_=M[i]; s=(s|a)&~b
    return s
def solve(m,v):
    used=[]; more=True
    while more:
        more=False
        for i,(a,b,_) in enumerate(M):
            if (a|b)&m and not(a&m&~v) and not(b&m&v): m&=~(a|b); used.append(i); more=True
    return m,used
res={}
for n,(m,v) in G.items():
    left,used=solve(m,v)
    if (s0^v)&left: print(n,'not reachable, stuck bits',bin((s0^v)&left).count('1')); continue
    order=used[::-1]
    for i in list(order):
        t=[j for j in order if j!=i]
        if not (play(s0,t)^v)&m: order=t
    res[n]=order; print(n,len(order),'swaps, final',play(s0,order).to_bytes(5,'little').hex())
for n in sorted(res,key=lambda n:(len(res[n]),sum(M[i][2][0] for i in res[n])))[:4]:
    print('---',n); f=s0
    for i in res[n]:
        a,b,(cost,R,s,t,ev)=M[i]; f=(f|a)&~b; h=host[ev]
        print('  swap in %s spot %s<->%s; event %d (%s of %03X %s, depth %s) -> %s'%('%03X'%R if R is not None else '-',s,t,ev,h[2],h[1],L[h[1]][:28],dist.get(h[1]),f.to_bytes(5,'little').hex()))
pickle.dump((res,M,host,EV,s0),open('../out/plan4.pkl','wb'))
