# irq_entry.py: which outside entry points into bank C2 / C1 / FF post job 1 or use the $0800 wait, and do they install the pointers first
import re, modules_lib as L
from irq_c2walk import walk
from modules_lib import r,w
def off(a): return a-0xC00000
# C2 entry vectors: C2:0000-002A and C2:A012 on
print('C2:A000..',[ '%04X:%02X %04X'%(0xA000+i,r[0x2A000+i],w(0xC2A000+i+1)) for i in range(0x12,0x40,3)])
ent={0xC20000+3*i:None for i in range(15)}
ent.update({0xC2A012+3*i:None for i in range(14)})
posts=[0xC20000|i for i in range(0xFFFC) if r[0x20000+i]==0x0C and w(0xC20000+i+1)==0x3000]
wait=[0xC20000|i for i in range(0xFFFC) if r[0x20000+i]==0x22 and r[0x20001+i:0x20004+i]==bytes([0,8,0])]
inst={0xC28C9D,0xC299F2,0xC28CC2,0xC29A17}
for e in sorted(ent):
    if r[off(e)] not in(0x4C,0x20): continue
    M=walk([(e,0,0),(e,1,0)],0xC20000,0xC30000); P={k[0] for k in M.seen}
    print('%06X -> %04X'%(e,w(e+1)),len(P),'posts',['%04X'%(p&0xFFFF) for p in posts if p in P],'installs',['%04X'%(p&0xFFFF) for p in inst if p in P],'outside',sorted({'%06X'%M.ins(p,m,x)[4] for p,m,x in M.seen if M.ins(p,m,x)[1]=='JSL' and not 0xC20000<=M.ins(p,m,x)[4]<0xC30000})[:12])
