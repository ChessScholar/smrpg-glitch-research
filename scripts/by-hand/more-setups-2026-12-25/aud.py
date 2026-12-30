import sys,os,time,array,math,ctypes as C
sys.path.insert(0,os.getcwd())
import rx
from b2 import *
buf=[]; 
cb=rx.AUDIOB_CB(lambda d,n:(buf.append(C.string_at(d,n*4)),n)[1]); e.lib.retro_set_audio_sample_batch(cb)
one=rx.AUDIO_CB(lambda l,r:buf.append(array.array('h',[l,r]).tobytes())); e.lib.retro_set_audio_sample(one)
def rec(slot,n):
    load(slot); buf.clear(); marks=[]
    for f in range(n): e.step('U')
    a=array.array('h'); a.frombytes(b''.join(buf)); return [ (a[i]+a[i+1])/2 for i in range(0,len(a),2)]
def onsets(m,n):
    spf=len(m)/n; H=int(spf/4); E=[]; prev=0
    for i in range(0,len(m)-H,H):
        s=0
        for j in range(i,i+H): d=m[j]-prev; prev=m[j]; s+=d*d
        E.append(math.log10(s/H+30))
    F=[max(0,E[i]-max(E[i-3:i])) if i>3 else 0 for i in range(len(E))]; r=[]
    for i in range(4,len(F)-4):
        if F[i]>0.25 and F[i]==max(F[i-4:i+5]): r.append((round(i/4,2),round(F[i],2)))
    return r,F
t0=time.time(); N=640; R=[]
for s in(1,0): m=rec(s,N); r,F=onsets(m,N); R.append((r,F)); print('slot',s+1,'samples per frame %.1f'%(len(m)/N),'onsets (frame, strength)',[x for x in r if x[0]>60][:60],round(time.time()-t0,1))
F=R[0][1][300:]; ac=[]
for lag in range(40,300): ac.append((sum(F[i]*F[i+lag] for i in range(len(F)-lag))/(len(F)-lag),lag/4))
print('beat period candidates in frames',[(round(l,2),round(v,4)) for v,l in sorted(ac,reverse=True)[:8]])
pickle.dump([r for r,_ in R],open(sys.argv[1]+'/ons.pkl','wb'))
