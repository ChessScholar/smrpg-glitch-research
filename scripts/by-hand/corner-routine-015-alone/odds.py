"""odds per try for every version with one model: gap between A and Reset ~ N(best,s ms), the game reads A 0-16.64 ms later; jump: tapping or one timed press"""
import math,pickle,os
Phi=lambda x:.5*(1+math.erf(x/2**.5))
def inwin(w,s,c=0):   # chance that gap error + frame phase lands in a window of w ms at the best aim (c = aim error)
    n=2000; return sum(Phi((w/2-(u/n-.5)*16.64-c)/s)-Phi((-w/2-(u/n-.5)*16.64-c)/s) for u in range(n))/n
b=[pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','b3_%d.pkl'%k),'rb')) for k in(0,1)]   # 0 = old file, 1 = new file: frame -> height
hh=lambda t,f:t[f][1] if t[f][4] else None
def dist(t,kind,s,center=243):
    D={}
    if kind=='tap':
        first=min(f for f in t if t[f][4]); W={}
        for per in (6,6.5,7,7.5,8):
            for j in range(80): f=first+int(per*j/80); W[f]=W.get(f,0)+1/400
    else:
        W={f:Phi((f+.5-center)/s)-Phi((f-.5-center)/s) for f in t if f>=235 and f<=310}
    for f,w in W.items():
        h=hh(t,f)
        if h is not None: D[h]=D.get(h,0)+w
    z=sum(D.values()); return {h:w/z for h,w in D.items()}
def pm(kind,s=None,c=243):
    a,d=dist(b[0],kind,s,c),dist(b[1],kind,s,c); return sum(a[h]*d.get(h,0) for h in a)
print('height match: tapping %.2f'%pm('tap'),'| one press, spread in frames:',{s:round(pm('one',s),2) for s in(1,1.5,2,3)},'| at the top (276.5)',{s:round(pm('one',s,276.5),2) for s in(1,1.5,2,3)})
pt,p2=pm('tap'),pm('one',2)
V={'one Reset, 015 alone, corner walk, one timed press':p2*.322+(1-p2)*.036,'same, tapping':pt*.322+(1-pt)*.036,
 '015 over 016, no walk, 3 items thrown away, tapping':pt*.15+(1-pt)*.04,'same, one timed press':p2*.15+(1-p2)*.04,
 '015 alone, sloppy walk (nothing matches)':.036,'never-used slot, 1 Reset (2.5 us, 2 of 64 heights)':.0025*2/64,
 'two Resets, 1st step (any landing 3C8-452)':.37}
for k,w in V.items(): print('%-58s effective %.4f ms'%(k,w),' 1 in',{s:round(1/inwin(w,s)) for s in(5,10,20)})
for s in(5,10,20):
    # second Reset: 2.07 ms window ending 1.6 ms before the first landing spot; late ones past 29.2 ms destroy the first result. best aim over c
    best=max((h/(h+l),h,l,aim) for aim in range(5,45) for h,l in [(sum(Phi((27.6-aim+16.64*(u+.5)/200)/s)-Phi((25.5-aim+16.64*(u+.5)/200)/s) for u in range(200))/200, sum(1-Phi((29.2-aim+16.64*(u+.5)/200)/s) for u in range(200))/200)] if h>.02)
    print('second Reset, spread',s,'ms: hit before spoiling %.2f (hit %.3f, spoil %.3f per try, aim %d)'%best)
