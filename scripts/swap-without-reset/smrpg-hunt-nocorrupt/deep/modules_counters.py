# modules_counters.py : every script command that adds to / subtracts from / stores a variable, by address (looking for counters with no cap)
import sys,os,collections
sys.path.insert(0,'../scripts'); os.chdir('../scripts')
import wm
from wm import D,homes,rom
import smrpg_events as E
o=collections.defaultdict(lambda: collections.defaultdict(set))
for i,ops in D.items():
    for k,op in enumerate(ops):
        for w in op['w']:
            if isinstance(w[0],int): o[w[0]][w[3]].add(i)
print(len(o),'addresses'); hows=collections.Counter(h for a in o for h in o[a]); print(hows)
for a in sorted(o):
    hs={h:v for h,v in o[a].items() if h not in('set','clear','setbit','clrbit')}
    if hs and not(0x3000<=a<0x3000): print('%04X'%a,{str(h)[:22]:(len(v),sorted(v)[:5]) for h,v in hs.items()})
