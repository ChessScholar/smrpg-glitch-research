from r2 import *
print('need'); bootd(D['012']); inn=e.room(); print('start',inn,e.pos()); e.step('D',70); e.step('',150); g=e.pos(); t=e.room(); print('outside',t,g)
e.load(pickle.load(open('../out/t4.st','rb')))
for _ in range(3): P('B',90)
print(hex(e.wram[0xB]),e.pos()); e.step('L',60); e.step('',120); print(e.room(),e.pos())
import time; T=time.time(); ok=srch(g[:2],inn,500); print('inn',ok,e.room(),e.pos(),time.time()-T); pickle.dump(e.save(),open('../out/t5.st','wb')) if ok else 0
