import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
from wm import D,homes
fl=[(0x7084,5),(0x7084,6),(0x7061,1),(0x705E,3),(0x7062,4),(0x7062,5),(0x7062,6),(0x7062,7),(0x705D,6),(0x7090,7),(0x7049,3),(0x7049,4),(0x7049,5),(0x704C,0)]
if len(sys.argv)>1: fl=[(int(a.split('.')[0],16),int(a.split('.')[1])) for a in sys.argv[1:]]
for a,b in fl:
    print('%04X.%d'%(a,b))
    for i,ops in D.items():
        for k,o in enumerate(ops):
            for w in o['w']:
                aa,bb,ww,how,v=w
                if isinstance(aa,int) and ((aa==a and (bb==b or bb is None)) or (bb is None and ww==2 and aa==a-1)):
                    print('    W ev%d.%d %s %s %s homes %s'%(i,k,o['raw'],how,v,' '.join(sorted(homes(i))[:5])))
            for c in o['cond']:
                if c[1][0]=='bit' and c[1][1]==a and c[1][2]==b: print('    R ev%d.%d ==%s homes %s'%(i,k,c[1][3],' '.join(sorted(homes(i))[:5])))
