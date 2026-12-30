# who.py addr[.bit] ... : every event/action that reads or writes an event-memory address (JP ROM)
import sys
from dumpev import *
import collections
ix=collections.defaultdict(lambda:[set(),set()])
calls=collections.defaultdict(set)
for kind,n,f in(('ev',4096,decode_event),('act',1024,decode_action)):
    for i in range(n):
        try: ops=f(rom,i)[2]
        except Exception as x: continue
        for o in ops:
            for k,j in(('r',0),('w',1)):
                for t in o[k]:
                    a=t[0]
                    for q in range(t[2] if t[2] else 1):
                        ix[(a+q)][j].add('%s%d%s%s'%(kind,i,'' if t[1] is None else ':b%d'%t[1],(t[3]+str(t[4])) if j else ''))
homes=collections.defaultdict(set)
for L in range(512):
    m,en,fs=rom.fields(L)
    if en is not None: homes[en].add('entr%d'%L)
    for f in fs: homes[f['event']].add('field%d'%L)
    for npc in rom.npcs(L):
        for it in npc['instances']:
            if 'event' in it: homes[it['event']].add('npc%d'%L)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a.startswith('h'): print(a,sorted(homes[int(a[1:])])); continue
        A=int(a,16); print('$%04X R'%A,sorted(ix[A][0])); print('      W',sorted(ix[A][1]))
