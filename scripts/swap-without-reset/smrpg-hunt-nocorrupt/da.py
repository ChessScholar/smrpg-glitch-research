import sys
from d65 import dis
from paths import ROMS
r=open(ROMS['JP'],'rb').read()
if len(r)%0x8000==0x200: r=r[0x200:]
if __name__=='__main__':
    for a in sys.argv[1:]:
        p=a.split(':'); ad=int(p[0],16); n=int(p[1]); m=int(p[2]) if len(p)>2 else 1; x=int(p[3]) if len(p)>3 else 0
        for l in dis(r,ad,n,m,x,out=1).split('\n'): print(' '.join(l.split()) if 0 else l[:7]+' '+l[22:])
        print()
