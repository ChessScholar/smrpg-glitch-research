# time to reach Swap without Bowser by hand: 015 alone vs the Tower route. Reset gap g ~ N(m,sd), pad read phase u ~ U(0,16.64), t=g-u after the game reads A
import math
Phi=lambda x:.5*(1+math.erf(x/math.sqrt(2)))
def P(m,sd,lo,hi,n=200):
    return sum(Phi((hi+u-m)/sd)-Phi((lo+u-m)/sd) for u in((i+.5)*16.64/n for i in range(n)))/n
ms=lambda c:29.26+(c-0x3C7)*.002578
EQ=.35                                      # measured: 28 of 80 pairs of jumps had equal height
START,END=ms(0),ms(0x7FE)+.05
def tab(kind,m,sd):
    e=P(m,sd,-99,START); late=P(m,sd,END,999); er=1-e-late
    w={'015':(ms(0x3C7),ms(0x444),ms(0x3C7),ms(0x3D5)),'T1':(ms(0x453),ms(0x59D),0,0),'T2':(ms(0x3C8),ms(0x59D),ms(0x3C8),ms(0x3D5))}[kind]
    h=EQ*P(m,sd,w[0],w[1])+(1-EQ)*(P(m,sd,w[2],w[3]) if w[3] else 0); return e,late,er-h,h
def best(kind,sd,boot,trip):
    load,jump,ask,store,menu=3,4,3,4,3      # seconds: A->room, wait+jump+save menu, move+question+A, save, X menu
    b=None
    for m10 in range(200,500,5):
        m=m10/10; e,l,er,h=tab(kind,m,sd)
        tr=boot+load+jump+ask; rep=boot+load+jump+store; chk=boot+load+menu
        t=tr+(e+l+h)*chk+(l+er)*rep+((l+h)*trip if kind!='015' else 0)
        if b is None or t/h<b[0]: b=(t/h,m,1/h,t,l)
    return b
if __name__=='__main__':
    # check the model against the measurement (equal fraction of the measured sets)
    for k,m,q,meas in(('T1',38.4,17/40,99/7759),('015',37.7,11/40,33/7849)):
        EQ=q; e,l,er,h=tab(k,m,10); print(k,'model 1 in %.0f early %.2f late %.2f'%(1/h,e,l),'measured 1 in %.0f'%(1/meas))
    EQ=.35
    for sd in(5,10,20):
        for boot in(7,12):
            a=best('015',sd,boot,0); o='sd %d, Reset to file select %d s: 015 alone 1 in %d, %.0f min'%(sd,boot,a[2],a[0]/60)
            for trip in(20,0):
                b=best('T1',sd,boot,trip); c=best('T2',sd,boot,trip); o+=' | Tower (check trip %ds) 1 in %d + 1 in %d, %.0f + %.0f + 12 = %.0f min'%(trip,b[2],c[2],b[0]/60,c[0]/60,(b[0]+c[0])/60+12)
            print(o)
