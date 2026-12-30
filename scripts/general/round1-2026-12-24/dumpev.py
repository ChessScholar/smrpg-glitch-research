import sys
sys.path.insert(0,r'..\analysis\tools')
from smrpg_static import *
from smrpg_events import *
T=r'..\analysis\tools'
rom=Rom(r'..\rom\SMRPG_J_bot.sfc',T+r'\names.json',T)
def s(o):
    w=lambda t:'%04X%s'%(t[0],'' if t[1] is None else '.%d'%t[1])
    e=[]
    if o['r']: e.append('r:'+','.join(w(x) for x in o['r']))
    if o['w']: e.append('w:'+','.join('%s%s%s'%(w(x),x[3],x[4]) for x in o['w']))
    if o['cond']: e.append('if '+'; '.join('%s->%06X'%(t,a) for a,t in o['cond']))
    for k,v in o.items():
        if k not in('off','op','n','r','w','cond','raw','queue'): e.append('%s=%s'%(k,v))
    return '%06X %-26s %s'%(o['off'],o['raw'][:26],' | '.join(e))
if __name__=='__main__':
    for e in sys.argv[1:]:
        print('== ev',e)
        for o in decode_event(rom,int(e))[2]:
            print(s(o))
            for q in o.get('queue',[]): 
                if q['r'] or q['w'] or 'warp' in q: print('      q',s(q))
