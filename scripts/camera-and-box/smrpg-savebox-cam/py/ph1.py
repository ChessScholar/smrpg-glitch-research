import sys
from phase import *
for a in sys.argv[1:]:
    r,route,d=a.split(','); (x,b,L)=f((int(r,16),route,d,None)); print(a,b)
    if L: print('   ',' '.join('%+d:%s'%(w,('%02X/%g,%g'%q) if q else 'miss') for w,q in L))
