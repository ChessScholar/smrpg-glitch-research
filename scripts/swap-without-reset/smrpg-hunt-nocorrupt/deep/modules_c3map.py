import pickle
from modules_lib import *
M=Map(lambda a:0xC30000<=a<0xC3E200)
M.add(0xC30000,1,0); M.add(0xC300DF,0,0,why='nmi'); M.add(0xC30302,0,0,why='irq')
tb=[w(0xC300BD+2*i) for i in range(17)]; print(['%04X'%t for t in tb])
for t in tb:
    if t: M.add(0xC30000|t,1,0,why='module')
for m_ in re.finditer(b'\xA0(..)\x20\x51\x06',r[0x30000:0x40000],re.S):
    v=m_.group(1)[0]|m_.group(1)[1]<<8; M.add(0xC30000|v,1,0,why='SA-1 from %04X'%(m_.start()+3)); 
M.run()
for _ in range(30):
    n=M.flush()
    if not n: break
pcs=sorted({k[0] for k in M.seen}); print(len(pcs),'bad',['%06X'%a for a in sorted(M.bad)]); print('ij',['%06X %s %X'%q for q in sorted(set(M.ij))])
segs=[];start=prev=pcs[0]
for a in pcs[1:]:
    if a-prev>6: segs.append((start,prev)); start=a
    prev=a
segs.append((start,prev)); print(len(segs),' '.join('%04X-%04X'%(a&0xffff,c&0xffff) for a,c in segs))
pickle.dump((M.seen,dict(M.src),{k:v for k,v in M.tables.items()}),open('modules_c3map.pk','wb'))
print({'%04X'%k[0]:['%04X'%t for t in v] for k,v in M.tables.items()})
