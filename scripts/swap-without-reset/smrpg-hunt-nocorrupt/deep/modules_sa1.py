# stores in the SA-1 parts of C3 (functions reached from JSR 0651 seeds), all modes except plain dp below 100h
import pickle,re,collections
from modules_lib import *
M=Map(lambda a:0xC30000<=a<0xC3E200)
seeds={}
for m_ in re.finditer(b'\xA0(..)\x20\x51\x06',r[0x30000:0x40000],re.S):
    v=m_.group(1)[0]|m_.group(1)[1]<<8; seeds[v]=m_.start()+3
S={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP'}
for v in sorted(seeds):
    M=Map(lambda a:0xC30000<=a<0xC3E200); M.add(0xC30000|v,1,0); M.run()
    for _ in range(9):
        if not M.flush(): break
    o=collections.defaultdict(list)
    for (pc,m,x) in sorted(M.seen):
        op,mn,mode,L,vv=M.ins(pc,m,x)
        if mn in S and mode not in('acc','imp','dp'): o[(mode,vv)].append('%04X'%(pc&0xffff))
    pl=sorted({'%04X'%(pc&0xffff) for (pc,m,x) in M.seen if b(pc)==0xAB})
    print('== %04X from %04X  instr %d PLB %s'%(v,seeds[v],len(M.seen),pl))
    print('   ',' | '.join('%s %X: %s'%(k[0],k[1],' '.join(sorted(set(a)))) for k,a in sorted(o.items())))
