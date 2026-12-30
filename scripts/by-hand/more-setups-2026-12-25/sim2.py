import sys,time,random
src=open(sys.argv[1]+'/sim.py').read().split('t0=time.time()')[0]; exec(src)
def batch(sg,sj,aim,refill=True):
    """try every old save once without looking, look only when just one untouched old save is left"""
    T=0;tries=0;S={k:['O',h(sj)] for k in(1,3,4)};P=set()
    def attack():
        nonlocal T,tries
        s=[k for k in S if S[k][0]=='O' and k not in P][0]; T+=MENU; tries+=1; o=outcome(sg,aim,S[s][1],h(sj),0)
        if o=='hit': S[s]=['HIT',0]; P.add(s)
        elif o=='late': S[s]=['N',0]; P.add(s)
        elif o=='early': P.add(s)
        else: S[s]=['bad',0]
    while tries<4000:
        T+=BOOT+SLACK+LOAD; known=[k for k in S if S[k][0]=='O' and k not in P]
        if len(known)>1: attack(); continue
        if P:
            s=sorted(P)[0]; P.discard(s); T+=LOOK
            if S[s][0]=='HIT': return T/60,tries
            if S[s][0]=='N':
                if len(known)>1: attack()
                continue
        for q in S:                       # an old save is loaded: refill what is known to be used up
            if S[q][0]!='O' and q not in P: T+=SAVE; S[q]=['O',h(sj)]
    return T/60,tries
def one(sg,sj,aim,m):                     # look after every try, but refill only from the reserve (no refill when a too early save is loaded)
    return run(sg,sj,aim,m)
random.seed(7); n=1500; t0=time.time()
for sg,sj in((20,2),(10,2),(10,1),(5,2),(5,1)):
    f=lambda g:sum(g()[0] for _ in range(n))/n
    A=min((f(lambda:run(sg,sj,a,False)),a) for a in(-3,0,3)); B=min((f(lambda:batch(sg,sj,a)),a) for a in(-3,0,3)); M=f(lambda:run(sg,sj,A[1],True))
    print('gap',sg,'jump',sj,'| look every time %.0f min (aim %+d) | look once per round %.0f min (aim %+d) | level mark %.0f min'%(A+B+(M,)),round(time.time()-t0,1))
