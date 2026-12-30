"""which held direction is needed after a load? mash B with '' or U or L..., compare 3C0-452 of the new saves made from O and N; and how long can the mashing go on after the hit"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
SD=1; src=open('j4.py').read().replace("WHO,SD=sys.argv[1],int(sys.argv[2])","WHO,SD='O',1"); exec(src[src.index('from cam3h'):src.index('C={}')].replace("%WHO","%'O'").replace("(WHO=='N')","PART"))
import glob
from collections import Counter
P={}
for f in glob.glob('../out/j5_*.pkl'):
    for w,q,p,d,d2 in pickle.load(open(f,'rb')):
        if fc(d2)==(48,164): P.setdefault('O' if '_O' in f else 'N',[]).append(d)
def ld(d): m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2)
def mh(h,lim=420):
    per=random.uniform(5.5,9); t=random.uniform(0,per); f=0; on=0
    while f<lim:
        if f>=t: on=3; t+=max(4,random.gauss(per,.7))
        e.step(h+'B' if on>0 else h); on-=1; f+=1
        if e.wram[0xB]==0xC3 and e.room()==16: return f
if PART<2:
    h=['','U'][PART]; out={'O':[],'N':[]}
    while time.time()-T0<45:
        for w in 'ON':
            ld(random.choice(P[w])); 
            if mh(h): e.step(h,60); out[w].append(saveto(3))
            else: print(w,'no menu')
    pickle.dump(out,open('../out/j6_%d.pkl'%PART,'wb')); print('held',repr(h),len(out['O']),len(out['N']),'cams',Counter((w,fc(q)) for w in out for q in out[w]),'heights',Counter('%02X'%q[0x3D4] for w in out for q in out[w]))
    R=Counter()
    for o in out['O']:
        for n in out['N']: R[(o[0x3D4]==n[0x3D4],sum(sum(n[:c])%65536==sum(o[:c])%65536 for c in range(0x3C3,0x453)))]+=1
    print('   (height equal, cuts that pass): pairs',dict(R)); o,n=out['O'][0],out['N'][0]; print('   differ',' '.join('%X:%02X/%02X'%(c,o[c],n[c]) for c in range(0x3C0,0x453) if o[c]!=n[c]))
else:
    ld(P['O'][0]); e.step('U',226); e.step('UB',3)
    k=0
    while e.wram[0xB]!=0xC3: e.step('U'); k+=1
    s=e.save(); r=[]
    for stop in range(10,150,10):
        e.load(s)
        for f in range(stop): e.step('UB' if f%7<3 else 'U')
        shut=False
        for f in range(200):
            e.step('')
            if e.wram[0xB]!=0xC3: shut=True; break
        r.append('%d:%s'%(stop,'CLOSED' if shut else 'ok'))
    print('hit',k,'frames after the press. mash on for N more frames ->',' '.join(r))
