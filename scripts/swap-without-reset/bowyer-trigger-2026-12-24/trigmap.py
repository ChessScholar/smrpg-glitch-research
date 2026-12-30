# FORCED positions: which script fires at each spot (2 px grid), standing still 4 frames; and where Mario really got to free in a sweep of holds from the arrival point
from common import *
t,slot=sys.argv[1],int(sys.argv[2]); e=start(t,slot); base=free232(e,t); g={}
for y in range(284,340,2):
    for x in range(472,564,2):
        e.load(base); e.setpos(x,y,0); c='.'
        for f in range(4):
            e.step('',1); k,v=look(e)
            if k=='event': c={2448:'B',2436:'b'}.get(v,'?'); break
        if c=='.' and e.pos()!=(x,y,0): c='m'
        g[x,y]=c
print(t,'B=2448 fires, b=2436 fires, .=nothing; columns x=472..562 step 2')
for y in range(284,340,2): print('%d '%y+''.join(g[x,y] for x in range(472,564,2)),end='  ' if t=='US' else '\n')
