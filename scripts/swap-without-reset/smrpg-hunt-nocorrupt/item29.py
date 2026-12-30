# save 029: replay the random presses used after the hidden code and log each change of item bytes; control = same presses without the code
from lab import *
import random
e=emu('JP'); SEQ=['D','U','R','L','E','S','E','S','B']; bag=lambda:bytes(e.wram[0x1F800:0x1F8B5])
for code in (1,0):
  for delay in (0,11):
    e.load(state('JP',29)); e.step('',10+delay); e.step('X',3); e.step('',120)
    if code:
        for b in SEQ: e.step(b,3); e.step('',12)
    s=e.save()
    for seed in range(4):
        e.load(s); random.seed(seed*31+29); a=bag(); out=[]; hist=[]
        for k in range(330):
            b=random.choice(['A','A','','A','B','X','D','U','L','R','Y','E','S']); e.step(b,2); e.step('',5); hist.append(b or '.')
            z=bag()
            if z!=a and len(out)<4:
                out.append((k,''.join(hist[-8:]),'tut',e.wram[0x9AA],'cursor',e.wram[0x928],[('%02X'%i,'%02X>%02X'%(a[i],z[i])) for i in range(0xB5) if a[i]!=z[i]][:6]))
            a=z
            if e.wram[0xB]!=0xC3: break
        if out: print('code' if code else 'control','delay',delay,'seed',seed); [print('   ',o) for o in out]
