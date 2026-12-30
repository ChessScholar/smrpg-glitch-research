# irq_c2walk.py: walk C2 code from the fight's interrupt handlers; list job posts, mailbox writes, and every store reached at interrupt time
import sys,pickle,collections
import modules_lib as L
from modules_lib import OPS,b,w
def walk(entries,lo,hi):
    M=L.Map(lambda a:lo<=a<hi)
    for a,m,x in entries: M.add(a,m,x)
    M.run()
    for _ in range(30):
        if not M.flush(): break
    return M
STO={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP'}
if __name__=='__main__':
    sets={'fight NMI 8F68':(0xC28F68,0xC20000,0xC30000),'level-up NMI 9C9D':(0xC29C9D,0xC20000,0xC30000),'credits NMI A899':(0xFFA899,0xFF0000,0x1000000),'draw NMI C1:00F6':(0xC100F6,0xC10000,0xC20000)}
    for n,(a,lo,hi) in sets.items():
        M=walk([(a,0,0)],lo,hi); P={}
        for (pc,m,x) in M.seen: P.setdefault(pc,(m,x))
        S=collections.defaultdict(list); ext=set(); mv=[]
        for pc,(m,x) in sorted(P.items()):
            op,mn,mode,ln,v=M.ins(pc,m,x)
            if mn in STO and mode!='acc':
                if mn in('MVN','MVP'): mv.append('%06X %s %04X'%(pc,mn,v)); continue
                S[(mode,v)].append('%04X'%(pc&0xFFFF))
            if mn=='JSL' and not(lo<=v<hi): ext.add('%06X>%06X'%(pc,v))
        print('##',n,len(P),'instr; outside calls',sorted(ext),'; indirect',[('%06X'%p,mo,'%04X'%v) for p,mo,v in M.ij],'; tables',{'%04X'%k[0]:len(v) for k,v in M.tables.items()},'; bad',['%06X'%x for x in M.bad])
        print('  block moves',mv)
        for (mode,v),l in sorted(S.items()): print('  %-8s %X : %s'%(mode,v,' '.join(l[:6])))
