# lowest level at which a page 2 move costs less than the page 1 move in its row (code + ROM tables only)
from paths import *
import itertools
N=['Mario','Peach','Bowser','Geno','Mallow']
SP='Jump,FireOrb,SuperJump,SuperFlame,UltraJump,UltraFlame,Therapy,GroupHug,SleepyTime,ComeBack,Mute,PsychBomb,Terrorize,PoisonGas,Crusher,BowserCrush,GenoBeam,GenoBoost,GenoWhirl,GenoBlast,GenoFlash,Thunderbolt,HPRain,Psychopath,Shocker,Snowy,StarRain'.split(',')
for t in ('JP','US'):
    d=open(ROMS[t],'rb').read()
    hit=[b for b in range(0x390000,0x3B0000) if d[b+5]==1 and d[b+20]==2 and d[b+40]==3 and d[b+60]==4 and d[b+80]==5]
    cost=None
    for b in range(0x390000,0x3B0000):
        if [d[b+12*i+2] for i in (0,1,2,3,4,5,6,7,0xB,0xD,0x18)]==[3,5,7,9,11,14,2,4,15,10,8]: cost=[d[b+12*i+2] for i in range(27)]; cb=b; break
    print(t,'learn table',[hex(h) for h in hit],'cost table',hex(cb) if cost else None,cost)
    if not hit or not cost: continue
    L=lambda lv,c: d[hit[0]+5*(lv-2)+c]
    print('  ',{lv:[SP[L(lv,c)] if L(lv,c)<27 else '-' for c in range(5)] for lv in range(2,19) if any(L(lv,c)<27 for c in range(5))})
    join={1:(9,[6,7]),2:(8,[0xC]),3:(6,[0x10]),4:(2,[0x15,0x16])}
    for c,(l0,mv) in join.items():
        best=None; front={frozenset(mv):()}
        for lv in range(l0+1,19):
            nf={}
            for m,how in front.items():
                for slot in range(1,5):
                    x=L(lv,slot); m2=m|{x} if x<27 else m; h=how+((lv,N[slot],SP[x]),) if (x<27 and slot!=c) else how+(((lv,'own',SP[x]),) if x<27 else ())
                    sw=sum(1 for q in h if q[1]!='own')
                    if m2 not in nf or sw<sum(1 for q in nf[m2] if q[1]!='own'): nf[m2]=h
            front=nf; ok=[]
            for m,h in front.items():
                o=sorted(m)
                for i in range(6,len(o)):
                    if cost[o[i]]<cost[o[i%6]]: ok.append((sum(1 for q in h if q[1]!='own'),SP[o[i]],cost[o[i]],'charged',SP[o[i%6]],cost[o[i%6]],h))
            if ok: print('  ',N[c],'first at level',lv,min(ok,key=lambda q:q[0])); break
        else: print('  ',N[c],'none by level 18')
