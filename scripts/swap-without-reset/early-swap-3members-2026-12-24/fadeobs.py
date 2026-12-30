# menu open/close at the L232 arrival point: which frames can Mario move, and what are 178/180 then
import pickle,os
from lab import *
e=emu('JP'); e.load(pickle.load(open(os.path.join(OUT,'JP_L232.st'),'rb'))); e.step('',60)
e.step('X',2); last=None
for f in range(330):
    b='' if f<110 else 'B' if f<113 else 'YD'
    e.step(b,1); c=(e.iram[0x178],e.iram[0x180],e.iram[0x16C]&15,e.pos()); 
    if c!=last: print(f,b,*c,flush=True); last=c
    if e.pos()[1]>325: break
