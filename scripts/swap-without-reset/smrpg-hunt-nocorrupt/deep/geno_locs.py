# World map spots: links, the flag bit of each link, and which events set that bit. args: spot numbers
import sys,os
a=sys.argv[1:]; sys.argv=sys.argv[:1]
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
from absfind import r as b
from wm import D,homes
def loc(n):
    o=0x3EF830+16*n; w=lambda k:b[o+k]|b[o+k+1]<<8
    nb=[]
    for k in range(4):
        v=w(8+2*k)
        if v!=0xFFFF: nb.append(('ESWN'[k],'%04X.%d'%(((v&0x1FF)>>3)+0x7045,v&7),b[o+9+2*k]>>1))
    return dict(go=bool(b[o+3]&0x40),ev=w(4)&0xFFF,show='%04X.%d'%(((w(2)&0x1FF)>>3)+0x7045,w(2)&7),nb=nb)
def setters(bit):
    A=int(bit[:4],16); k=int(bit[5]); out=[]
    for i,ops in D.items():
        for o in ops:
            for t in o['w']:
                if t[0]==A and t[1]==k and t[3]=='set':
                    H=homes(i) if callable(homes) else homes.get(i,[])
                    out.append((i,str(H)[:60]))
    return out
for n in a:
    L=loc(int(n)); print(n,L)
    for d,bt,m in L['nb']: print('    %s -> %d by %s set by'%(d,m,bt),setters(bt)[:6])
