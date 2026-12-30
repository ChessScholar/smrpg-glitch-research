# Shared parts. c = stopping point: the first c bytes are new, the rest is still the old save.
import json,base64,os,math
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=lambda n:json.load(open(H+'/data/'+n,encoding='utf8'))
G=J('game.json'); PER=0.002566; T0=26.78; FR=16.639      # ms per byte (144 bytes = 0.3695 ms measured), start of the copy after the game reads A, frame
WHO='Mario Peach Bowser Geno Mallow'.split()
class Save:
    def __init__(s,key,desc,step,data,kind='card'):
        s.key,s.desc,s.step,s.kind=key,desc,step,kind; s.d=bytes(data[:0x7FE]); s.pre=[0]*0x7FD
        t=0
        for i in range(0x7FC): t+=s.d[i]; s.pre[i+1]=t
def ok(d): return (sum(d[:0x7FC])&0xFFFF)^0xFFFF==d[0x7FC]|d[0x7FD]<<8
def load(cards=()):
    L=[Save(x['key'],x['desc'],x['step'],base64.b64decode(x['data']),x['kind']) for x in J('saves.json')]
    for spec in cards:                                       # own .srm: file.srm:slot or file.srm:slot:key:step
        import re
        m=re.match(r'^(.*\.\w+):(\d)(?::(\w+))?(?::([\d.]+))?$',spec); f,sl,k,st=m.groups(); b=open(f,'rb').read(); i=int(sl)-1
        s=Save(k or 'c%s'%sl,os.path.basename(f)+' slot '+sl,float(st or 99),b[i*0x800:i*0x800+0x7FE]); assert ok(s.d),spec+' is not a loadable save'
        L=[x for x in L if x.key!=s.key]+[s]
    return L
room=lambda d:d[0x3C0]|(d[0x3C1]&1)<<8
rname=lambda r:G['rooms'][r] if r<len(G['rooms']) else 'room %X'%r
def party(d): n=d[0x3C2]; return [d[0x3C3+i] if i<5 else 0 for i in range(min(n,9))]
ptxt=lambda p:'+'.join(WHO[x] if x<5 else '?%d'%x for x in p)
place=lambda d:(G['places'].get(str(d[0x4CF]&63)) or ['?','?'])[1]
# Bytes that repeat when both saves are made at the same save box, by the same walk (measured on the 015-alone and Mario's Pad cards)
HEIGHT=0x3D4; CAM=range(0x3D8,0x3E8)
WALK=frozenset([0x3C0,0x3C1]+list(range(0x3C9,0x3E8))+list(range(0x3F0,0x437))+list(range(0x490,0x4B0))+[0x4CE,0x4CF])
HC=frozenset([HEIGHT,0x3D5,0x40A]+list(CAM))
def runs(N,O,mode):
    """all stretches of stopping points, as [first,last,off]; off = how much the new front is above the old front (0 = loads).
    mode A as saved, B same height and camera (only if both saves stand at the same spot), C both made at the same save box the same way"""
    skip={'A':(),'B':HC,'C':WALK}[mode]; n,o=N.d,O.d
    df=[i for i in range(0x7FC) if n[i]!=o[i] and i not in skip]
    if not df: return []
    out=[]; off=0
    for a,b in zip(df,df[1:]+[None]):
        off+=n[a]-o[a]
        if b is None: break
        out.append([a+1,b,off])
    return out
def fits(off): return off%65536==0
def sgn(x): x%=65536; return x-65536 if x>32767 else x
def content(N,O,c,mode='A'):
    d=N.d[:c]+O.d[c:]; r=room(d); return d,('box' if mode=='C' else '%03X'%r)
def bits(N,O):
    """story bits 430-48F that differ, in save order: (byte,bit,1 = on in the new save)"""
    return [(i,k,N.d[i]>>k&1) for i in range(0x430,0x490) if N.d[i]!=O.d[i] for k in range(8) if (N.d[i]^O.d[i])>>k&1]
flagname=lambda i,k:'%04X.%d'%(i-0x3F0+0x7000,k)
def repeats(c,mode):
    r=[]
    if c>0x3C0 and mode!='A': r.append('same save box')
    if c>0x3D4: r.append('box height')
    if c>0x3D8: r.append('camera')
    if c>0x40A: r.append('walked-up or loaded the same way')
    if c>0x3F0: r.append('same way in')
    return r
def phi(x): return .5*(1+math.erf(x/math.sqrt(2)))
def odds(c1,c2,sd=10,gap=None):
    """1 in N for stopping points c1..c2 (a person who aims well, hand spread sd ms). The pad is read once a frame, so the A press adds up to one frame."""
    a=T0+c1*PER; b=T0+(c2+1)*PER; gap=gap or (a+b)/2+FR/2; p=0
    for i in range(48):
        u=FR*(i+.5)/48; p+=phi((b+u-gap)/sd)-phi((a+u-gap)/sd)
    return 48/p
ms=lambda n:n*PER
