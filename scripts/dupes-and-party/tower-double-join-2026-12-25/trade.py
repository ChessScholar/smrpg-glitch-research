# is there a small Moleville shop trade that makes the reversed pair (after-Bowser over before-Bowser) fit for cuts 453-59C?
import sys,itertools,argparse
sys.path.insert(0,'.')
from sv import load
P={5:70,7:20,8:36,9:50,0xA:42,0x25:7,0x29:22,0x2A:22,0x2B:22,0x2C:22,0x61:20,0x63:10,0x64:30,0x66:5,0x67:4,0x69:2,0x6B:400,0x6F:1,0x81:246,0x83:400}
SHOP=[8,9,0xA,0x29,0x2C,0x2A,0x2B,0x61,0x64]; KEEP={5,7,0x6B,0x81,0x83}
S=lambda c:(c&255)+(c>>8)
def solve(f,need,kmax=5):
    own=[x for x in f[0x64:0xA0] if x!=255]; c0=f[0xAF]|f[0xB0]<<8; out=[]
    ops=[('buy',i,-P[i],i-255) for i in SHOP]+[('sell',i,P[i]//2,255-i) for i in sorted(set(own)) if i in P and i not in KEEP]
    for k in range(kmax+1):
        for q in itertools.combinations_with_replacement(ops,k):
            if any(q.count(x)>own.count(x[1]) for x in q if x[0]=='sell') or any(x[0]!=y[0] and x[1]==y[1] for x in q for y in q): continue
            c=c0+sum(x[2] for x in q)
            if 0<=c<=999 and c0+sum(x[2] for x in q if x[0]=='buy')>=0 and sum(x[3] for x in q)+S(c)-S(c0)==need: out.append(([(o,'%02X'%i) for o,i,_,_ in q],c))
        if len(out)>=3: break
    return c0,out[:4]
N,O=load(16)[1],load(15)[1]
# both saves made by the same corner routine: camera, height and room bytes equal; only story bytes differ
story={0x3C2:1,0x3C6:2,0x443:0xC0,0x452:4}
stats=sum(N[:0x3C0])-sum(O[:0x3C0]); print('items+stats differ by',stats,'story bytes by',sum(story.values()))
d=stats+sum(story.values())
print('trade on the after-Bowser file, needs',-d,solve(N,-d)); print('trade on the before-Bowser file, needs',d,solve(O,d))
for w,c in(('today, party of 3',125),('new, first Reset 453-59C',330),('new, second Reset 3E8-59C',437)): print('%-28s %3d cuts %.2f ms  1 in %d'%(w,c,c*52/21477.27,round(187*125/c)))
