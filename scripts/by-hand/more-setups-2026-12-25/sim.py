"""minutes to a hit by hand, calculated. times in s: BOOT reset->file picked 11.5, LOAD file picked->jump 4.1, MENU jump->A on Yes 3.5, SLACK 2 per boot, LOOK X menu 4, SAVE one more jump+save 7"""
import random,pickle,os,time
b=pickle.load(open('../out/b3_1.pkl','rb')); HT={k:v[1] for k,v in b.items() if v[4]}
BOOT,LOAD,MENU,SLACK,LOOK,SAVE=11.5,4.1,3.5,2,4,7
def h(sj): 
    while True:
        f=round(random.gauss(243,sj))
        if f in HT and f>=239: return HT[f]
def outcome(sg,aim,ho,hn,shift):
    t=random.gauss(29.42+aim,sg)+8.32-16.64*random.random()+shift
    if t<26.77: return 'early'
    if t<29.26: return 'eb'          # empty, the later half of the slot is still old
    if t<29.58: return 'hit' if ho==hn or t<29.296 else ('ebm' if t<29.62 else 'lb')
    if t<32.04: return 'lb'          # empty, Swap bit gone
    return 'late'
def run(sg,sj,aim,marker,rng=None):
    T=0;tries=0;S={1:('O',h(sj)),3:('O',h(sj)),4:('O',h(sj))}; todo=None   # todo: slot whose result must be looked at
    loaded=None
    while tries<4000:
        good=[s for s in S if S[s][0]=='O' and s!=todo]
        if loaded is None:
            T+=BOOT+SLACK
            if todo is not None:
                T+=LOAD+LOOK; r=S[todo][0]; s=todo; todo=None
                if r=='HIT': return T/60,tries
                loaded='N' if r=='N' else 'O'
                if loaded=='O':
                    for q in S:
                        if S[q][0]!='O': T+=SAVE; S[q]=('O',h(sj))
                    loaded=None; continue
            elif len(good)<=1:            # keep one: load it and refill the others
                T+=LOAD; 
                for q in S:
                    if S[q][0]!='O': T+=SAVE; S[q]=('O',h(sj))
                continue
            else: T+=LOAD; loaded='N'
        good=[s for s in S if S[s][0]=='O']
        if len(good)<=1: loaded=None; todo=None; continue
        s=good[0]; T+=MENU; tries+=1; o=outcome(sg,aim,S[s][1],h(sj),0); loaded=None
        if o=='hit': S[s]=('HIT',0); todo=s
        elif o=='late': S[s]=('N',0); todo=s
        elif o=='early': todo=None if marker else s
        else: S[s]=('bad',0)
    return T/60,tries
t0=time.time(); random.seed(5)
def avg(sg,sj,aim,m,n): 
    r=[run(sg,sj,aim,m) for _ in range(n)]; return sum(x for x,_ in r)/n,sum(y for _,y in r)/n
for sg,sj in((20,2),(10,2),(10,1),(5,2),(5,1)):
    best=None
    for aim in(-4,0,4): 
        a=avg(sg,sj,aim,False,150); best=min(best or (9e9,),a+(aim,))
    m=avg(sg,sj,best[2],True,150)
    print('gap spread',sg,'ms, jump spread',sj,'frames: %.0f min, %.0f tries, best aim %+d ms | with a level mark %.0f min'%(best+(m[0],)),round(time.time()-t0,1))
