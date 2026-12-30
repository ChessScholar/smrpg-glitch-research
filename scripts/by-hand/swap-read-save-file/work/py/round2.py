"""round.py WAY GAPSD JUMPSD SEED NAME : one whole round from power-on. normal saves -> setup -> tries with random timing (nothing aimed) -> Swap screen opened, saved, Reset, loaded, opened again.
WAY A: one Reset, the player looks at the slot after each try. WAY B: one try per old slot, then the save file is read; near misses get a trade and a 2nd Reset. JUMPSD 0 = B is just mashed"""
import importlib,time; T=importlib.import_module('try'); from cam import *; from shop import *; import scan; sys.path.insert(0,'../..'); import read_save as RS; from setup import setup,saveon; from rescue import one,mashjump; from v import human
way,g,j,seed,name=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; LIM=float(sys.argv[6]) if len(sys.argv)>6 else 900
OPS={1:[('buy',8),('buy',8),('sell',0x66),('sell',0x66)],2:[('buy',8),('buy',8),('sell',0x66),('sell',0x67)],4:[('buy',0xA),('buy',0xA),('sell',0x63),('sell',0x67)],6:[('buy',8),('buy',8),('sell',0x67),('sell',0x69)],
 9:[('buy',8),('buy',9),('sell',0x63),('sell',0x67)],12:[('buy',0x2A),('sell',0x2B)],-192:[('buy',0x64),('sell',0x2B),('sell',0x67)]}
W=open('../log/%s.txt'%name,'w'); t0=time.time()
def P_(*a): print(*a,file=W,flush=True)
rng=random.Random(seed); L=T.Lab(open('../cards/start_card_sloppy.bin','rb').read()[:0x2000],rng); e=L.e; L.tofs(); L.n=0
P_('way',way,'gap spread',g,'ms, jump spread',j or 'mash','seed',seed); r=setup(L,P_); P_('setup saves',r,'frames',L.n); assert r
CARD=bytes(e.bwram[:0x2000]); N=CARD[0x800:0xFFE]; O=CARD[:0x7FE]; tries=0; frames=0; cards=1; res={}
def put(c): L.card=c; L.put(); assert L.tofs()
def attempt(tg):
    global tries,frames
    for _ in range(5):
        L.n=0
        if L.pick(1) and (L.jump(j) if j else mashjump(L)) and L.saveask(tg): break
        e.lib.retro_reset(); L.tofs()
    gap=rng.gauss(37.7,g); w=rng.uniform(0,T.F); c,_=L.reset(gap-w,tg); L.tofs(); tries+=1; frames+=L.n; tries%50 or P_('..',tries,'tries',time.strftime('%H:%M:%S')); k=RS.look(T.S(e,tg),N,O); res[k[0]]=res.get(k[0],0)+1
    if k[0] in('HIT','NEAR'): P_('try',tries,'slot',tg+1,'Reset %.3f ms after A is read'%(gap-w),k)
    return k
hit=None; good=[0,2,3]; near=0; second=0
while hit is None and time.time()-t0<LIM:
    if way=='A':
        if not good: put(CARD); good=[0,2,3]; cards+=1
        k=attempt(good[0])
        if k[0]=='HIT': hit=good[0]
        elif k[0]!='early': good.pop(0)
    else:
        ks=[attempt(tg) for tg in (0,2,3)]; K=[(tg,k) for tg,k in zip((0,2,3),ks)]
        h=[tg for tg,k in K if k[0]=='HIT']; q=[(tg,k) for tg,k in K if k[0]=='NEAR' and RS.trade(N,k[1])]
        if h: hit=h[0]; break
        if q:
            tg,k=q[0]; near+=1; L.pick(1); L.st('A',3); L.st('',300); settle(e); ok=toshop(e) and trade(e,RS.trade(N,k[1])[0],P_) and home(e); settle(e); human(e,0x151,'uLULU',rng)
            for i in range(300):
                e.step('UB' if i%9<4 else 'U',1)
                if mode(e)!=0xC0: break
            sv_=saveon(L,1); M=bytes(e.bwram[:0x2000]); N2=T.S(e,1); w=[c for c in range(1,0x7FC) if T.ok(N2[:c]+T.S(e,tg)[c:])]; P_('trade for D',k[1],ok,sv_,'coins',N2[0xAF]+256*N2[0xB0],'2nd Reset window',len(w),'cuts')
            for i in range(200):
                L.n=0; r,t=one(L,g,N2,tg); second+=1; frames+=L.n; res['2nd '+r]=res.get('2nd '+r,0)+1
                if r=='HIT': P_('2nd Reset hit on its try',i+1,'at %.3f ms'%t); hit=tg; break
                put(M)
            if hit is not None: break
        put(CARD); cards+=1
P_('result',('HIT in slot %d'%(hit+1)) if hit is not None else 'no hit in the time','tries',tries,'2nd tries',second,'all',tries+second,res,'card copies',cards,'near misses worked on',near,'emulator frames in tries',frames)
if hit is None: sys.exit()
# the hit: load, X, last line, A, look; close, save on slot 2; Reset; load it, open Swap again
def openswap(tag):
    if not settle(e): return 'not controllable'
    m=e.iram[0x32]; P(e,'X',90); png(e,name+tag+'x'); P(e,'U',30); P(e,'A',120); png(e,name+tag+'s'); return 'party size %d, members %s, Swap flag %d'%(m,[e.iram[0x33+i] for i in range(m)],e.bwram[0x3062]>>2&1)
L.pick(hit); e.step('A',3); e.step('',300); P_('room %X'%e.room(),'after loading:',openswap('_1'))
for i in range(8):
    if mode(e)==0xC0: break
    P(e,'B',70)
settle(e); human(e,0x151,'uLULU',rng)
for i in range(300):
    e.step('UB' if i%9<4 else 'U',1)
    if mode(e)!=0xC0: break
P_('saved on slot 2:',saveon(L,1)); x=T.S(e,1); P_('slot 2: loads',T.ok(x),'members',x[0x3C2],'Swap',x[0x452]>>2&1,'coins',x[0xAF]+256*x[0xB0]); L.pick(1); e.step('A',3); e.step('',300); P_('loaded again:',openswap('_2')); open('../cards/%s_end.bin'%name,'wb').write(bytes(e.bwram[:0x2000])); P_('DONE seconds %.0f'%(time.time()-t0))
