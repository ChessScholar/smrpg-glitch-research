# irq_shared.py: S-CPU fight code (bank C2, D=0) that uses the scratch the interrupt also changes: dp $40-$47, $80-$87 and the maths registers $4202-$4206, $4214-$4217
import re
from modules_lib import r,w
from irq_c2walk import walk
import modules_lib as L, pickle, os, collections
def table_walk():
    M=L.Map(lambda a:0xC20000<=a<0xC30000)
    def table(base,bank):
        k=(base,bank)
        if k not in M.tables:
            out=[]; a=base; lo=0x10000
            while a<lo and len(out)<256:
                t=w(bank|a)
                if t<0x100 or abs(t-base)>0x3000: break
                out.append(t); a+=2
                if t>base: lo=min(lo,t)
            M.tables[k]=out
        return M.tables[k]
    M.table=table
    for a in (0xC20009,0xC2000C,0xC2000F,0xC20012,0xC2A012,0xC2A015,0xC2A018,0xC2A01B,0xC2A01E,0xC2A021,0xC2A024,0xC2A027,0xC2A02A,0xC2A02D,0xC2A036,0xC2A039,0xC2A03C): M.add(a,0,0)
    M.run()
    for _ in range(30):
        if not M.flush(): break
    return M
M=table_walk(); print('instr',len({k[0] for k in M.seen}),'tables',len(M.tables))
pickle.dump((dict(M.seen),M.tables),open('irq_c2map.pk','wb'))
S=collections.defaultdict(list)
for pc,m,x in sorted(M.seen):
    op,mn,mode,ln,v=M.ins(pc,m,x)
    if mode in('dp','[dp]','[dp],y','(dp)','(dp),y') and (0x40<=v<=0x47 or 0x80<=v<=0x87): S['%02X'%v].append('%04X %s'%(pc&0xFFFF,mn))
    if mode in('abs','long') and (0x4202<=(v&0xFFFF)<=0x4206 or 0x4214<=(v&0xFFFF)<=0x4217) : S['%04X'%(v&0xFFFF)].append('%04X %s'%(pc&0xFFFF,mn))
for k in sorted(S): 
    u=sorted(set(S[k])); print(k,len(u),' '.join(u)[:900])
