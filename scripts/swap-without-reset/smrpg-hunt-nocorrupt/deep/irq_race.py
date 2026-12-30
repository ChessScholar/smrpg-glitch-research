# irq_race.py: what an out-of-range "random of 3" (0..99) picks as enemy attack number (AI command E0, C2:A42C) and where that number's script pointer leads
import sys, collections; sys.path.insert(0,'../scripts')
from da import r
w=lambda a:r[a]|r[a+1]<<8
F=0x390000
ai=w(F+0x10); att=w(F+0x14)
n_ai=(min(w(F+ai+2*i) for i in range(256))-ai)//2
def cnt(t):
    lo=0x10000;i=0
    while t+2*i<lo: lo=min(lo,w(F+t+2*i)); i+=1
    return i,lo
print('AI table F9:%04X, entries %d first %04X'%(ai,*cnt(ai))); na,fa=cnt(att); print('attack table F9:%04X, entries %d first %04X'%(att,na,fa))
LN={0xE0:4,0xE1:4,0xE2:2,0xE3:2,0xE5:2,0xE6:3,0xE7:3,0xE8:2,0xEA:4,0xEB:3,0xEC:1,0xED:2,0xEF:2,0xF0:4,0xF1:4,0xF2:3,0xF3:3,0xF4:4,0xFB:1,0xFC:4,0xFD:1,0xFE:1,0xFF:1}
tot=collections.Counter(); bad=collections.Counter(); per=[]
sp=[]
for i in range(cnt(ai)[0]):
    p=w(F+ai+2*i); ff=0; start=p
    for _ in range(400):
        op=r[F+p]
        if op in(0xE0,0xF0):
            v=[r[F+p+1+k] for k in range(100)]
            if op==0xE0:
                over=[x for x in v[3:] if x>=na and x!=0xFB]; per.append((i,p,len(over)))
                for x in over: bad[x]+=1
                tot['E0']+=1
            else: sp.append((i,p,sum(x>=0x40 and x!=0xFB for x in v[3:]))); tot['F0']+=1
        if op==0xFF:
            ff+=1
            if ff==2: break
        p+=LN.get(op,1)
print(dict(tot)); print('mean share of the 100 rolls giving a number past the attack table: %.1f'%(sum(x[2] for x in per)/max(1,len(per))))
print('lowest enemies with E0:',per[:40])
print('number -> script pointer it would start:'); 
for x,c in sorted(bad.items()): print('%02X x%d -> F9:%04X [%s]'%(x,c,w(F+att+2*x),' '.join('%02X'%r[F+((w(F+att+2*x)+k)&0xFFFF)] for k in range(10))))
