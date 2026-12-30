# every indexed / pointer store and block move in the clean code map (trace.pk made by tables_trace.py)
import sys,pickle,collections
sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
from da import r
from d65 import OPS,LEN
seen,lab,tabs=pickle.load(open(sys.argv[1]+'/trace.pk','rb'))
W={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP'}
rows=[]
for pc in sorted(seen):
    mn,mode=OPS[r[pc-0xC00000]]
    if mn not in W or mode in('acc','abs','dp'): continue
    ss={s[0] for s in seen[pc]}; m=min(s[0] for s in ss); L=LEN[mode]; v=int.from_bytes(r[pc-0xC00000+1:pc-0xC00000+1+L],'little')
    rows.append((mode,v,pc,mn,sorted({'??' if s[2] is None else '%02X'%s[2] for s in ss}),sorted({'??' if s[3] is None else '%04X'%s[3] for s in ss}),m))
if __name__=='__main__':
    g=collections.defaultdict(list)
    for q in rows: g[(q[0],q[1],tuple(q[4]),tuple(q[5]) if 'dp' in q[0] else ())].append(q)
    for k in sorted(g): print('%-7s %06X B=%s D=%s'%(k[0],k[1],','.join(k[2]),','.join(k[3])),' '.join('%s%s@%06X'%(q[3],'b' if q[6] else 'w',q[2]) for q in g[k]))
