"""calc.py : expected tries. A = one Reset, hit only if height is 45. B = one Reset plus rescue: the save file is read afterwards, a landing with a wrong total gets a second Reset (804 cuts)."""
import random,math
F=16.639; PER=.002566; T7=29.26
def p(a,b,g,n=2000000,mean=None):
    lo=T7+(a-0x3C7)*PER; hi=T7+(b+1-0x3C7)*PER; mean=mean or (lo+hi)/2+F/2; s=0; N=400
    for i in range(N):
        w=(i+.5)/N*F; z=lambda x:.5*(1+math.erf((x-mean)/g/2**.5)); s+=z(hi+w)-z(lo+w)
    return s/N
def h45(s):
    z=lambda x:.5*(1+math.erf(x/s/2**.5)); ok=lambda a,b:z(b-246.5)-z(a-246.5); return ok(245,248)/ok(241,999)
for g in (5,10,20):
    A=p(0x3C7,0x443,g); L=p(0x3C2,0x452,g); W=p(0xB1,0x3D4,g); a14=p(0x3C7,0x3D4,g); m48=p(0x3C7,0x3F6,g)
    print('gap %d: window alone 1 in %.0f, any landing 1 in %.0f, 2nd Reset 1 in %.1f'%(g,1/A,1/L,1/W))
    for s in (.75,1,1.5,2,None):
        q=h45(s) if s else .3; hit=q*A+(1-q)*a14; print('   jump spread %s: height 45 %.0f%%  A 1 in %.0f   B %.0f tries in all   012 over 016 (48 cuts) 1 in %.0f'%(s or 'mash B',100*q,1/hit,1/L+(1-hit/L)/W,1/(q*m48+(1-q)*a14)))
