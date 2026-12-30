# cutf.py cut  : like a real mixed file (all bytes below the cut from 020, except room/position/705D.0/camera kept from 019)
import sys, pickle
from t4 import *
from mk import *
def mixfile(cut,keep=(0x3C0,0x3C1)+tuple(range(0x3C8,0x3F0))+(0x44D,)):
    f,b=load(19); o=b[:0x800]; n=load(20)[1][:0x800]; s=bytearray(o)
    for i in range(cut):
        if i not in keep: s[i]=n[i]
    return fix(s),b
if __name__=='__main__':
    cut=int(sys.argv[1],16); s,b=mixfile(cut); e=emu('JP'); print(boot_checkpoint(e,card([s],0,b)),info(e)[1]); e.step('',30)
    print('%03X'%e.room(),e.pos()); st=e.save(); pickle.dump(st,open('../out/cut_%03X.st'%cut,'wb'))
    p,g,q=bfsx(e,st,isev(669),maxn=1500); print('straight',g)
    if not q:
        e.load(st); e.step('D',56); settle(e); print('%03X'%e.room()); p,g,q=bfsx(e,e.save(),isev(673)); print(g); 
        if q:
            e.load(q); settle(e); e.step('',60); p,g,q=bfsx(e,e.save(),isev(669),maxn=1500); print('after door',g)
    if q: e.load(q); settle(e); e.step('',90); print('%03X'%e.room(),e.pos(),e.iram[0x32],bytes(e.iram[0x33:0x39]).hex()); shot(e,'../out/cut_%03X.png'%cut); pickle.dump(e.save(),open('../out/cutin_%03X.st'%cut,'wb'))
