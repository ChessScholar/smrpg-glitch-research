# second and later bounces on the trampoline (event 1819 already used): height, in-air bit $200C.6, control, thread
from lab import *
import pickle
e=emu('JP'); s=pickle.load(open('../out/pit_free.st','rb')); b=e.bwram; I=e.iram
raw=lambda k=0:tuple((b[0x2000+96*k+i]|b[0x2001+96*k+i]<<8)/16 for i in (0,2,4))
for lab,seq in (('jump on from the front',[('U',2),('UB',25)]),('jump on while running',[('UYB',25)])):
    e.load(s); print(lab,'start',raw(),'shy',raw(10),'chest',raw(13)); last=None; o=[]; k=0
    for bt,n in seq+[('',260)]:
        for q in range(n):
            e.step(bt,1); k+=1; z=raw(); st=(b[0x200C]>>6&1,I[0x113],I[0x16C],I[0x16E]|I[0x16F]<<8)
            if st!=last: o.append('f%d z%.1f y%.0f air%d btn%02X t%02X e%d'%((k,z[2],z[1])+st)); last=st
            top=z
    print('   ','\n    '.join(o[:40])); print('end',raw(),e.room(),hex(e.wram[0xB]))
