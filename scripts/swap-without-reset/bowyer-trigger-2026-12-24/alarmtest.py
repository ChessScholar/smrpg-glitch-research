# positive control (FORCED): Mario placed just past the trigger must raise the alarm, and must be free to move
from common import *
t,slot=sys.argv[1],int(sys.argv[2]); e=start(t,slot); base=free232(e,t)
for p in ((496,296),(480,296),(464,288)):
    e.load(base); e.setpos(*p,0); r=[]
    for f in range(20): e.step('UL',1); r.append(look(e)[0])
    print(t,'placed',p,'->',e.pos(),'alarm frames',r.count('OUT'),'of 20',collections.Counter(r))
