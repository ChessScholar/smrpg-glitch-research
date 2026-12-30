# is the ev2448 trigger jumpable? trace from the L232 arrival point. arg: tag
import sys,pickle,os
from lab import *
t=sys.argv[1]; e=emu(t); e.load(pickle.load(open(os.path.join(OUT,t+'_L232.st'),'rb')))
for k in range(200):
    e.step('',1)
    if e.iram[0x16C]&15==0 and k>20: break
print(t,'script idle at',k,e.pos(),'flags',hex(e.iram[0x16C])); s=e.save()
def tr(seq,label):
    e.load(s); out=[]; f=0
    for b,n in seq:
        for _ in range(n):
            e.step(b,1); f+=1; out.append((f,)+e.pos()+(e.iram[0x16C]&15,))
            if e.iram[0x16C]&15: print(label,'EVENT f%d'%f,out[-8:]); return
    print(label,'no event',out[-1],'zmax',max(o[3] for o in out),'ymin',min(o[2] for o in out))
tr([('',30)],'idle'); tr([('B',40)],'jump in place'); tr([('U',60)],'walk up'); tr([('YU',60)],'run up')
for w in range(0,12,1): tr([('YUB',30),('YU',30)] if w==0 else [('B',w),('YUB',30),('YU',30)],'rise %d then up'%w)
