import sys; sys.argv=['x','1','1','LUL']
from cam3h import *
from ff import D
import random,pickle
random.seed(7); R=random.randint
def bootd(d,b='',n=245):
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d[:0x7FE]; m[0x7FE]=0; m[0x7FF]=CARD[0x7FF]; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step(b,n)
def corner():
    for t in range(5):
        e.step('D',70); e.step('',R(120,150))
        for k in range(200):
            e.step('U')
            if e.room()==0x151: break
        e.step('',R(130,170)); e.step('U',R(7,16)); e.step('',R(2,15))
        for ch in 'LULU': e.step(ch,R(75,120)); e.step('',R(0,12))
        if e.pos()[:2]==(32,104): return t+1
def lowhop():
    b=e.save()
    for _ in range(30):
        e.load(b); e.step('',R(0,63))
        if hop('U') and e.u16(e.bwram,0x2004)&0xFF<0x5A: return True
def redo(d):   # corner save -> reload -> hop with Up held -> save
    bootd(d); c=corner(); ok=lowhop(); q=saveto(3); return c,ok,q
if __name__=='__main__':
    out={}
    for n in('011','012','015','016'):
        c,ok,q=redo(D[n]); out[n]=q; print(n,c,ok,f(q),'sum ok',(sum(q[:0x7FC])&0xFFFF)^0xFFFF==(q[0x7FC]|q[0x7FD]<<8),flush=True)
    pickle.dump(out,open('../out/r1.pkl','wb'))
    b=out['016']
    for n in('011','012','015'):
        a=out[n]; print(n,'vs 016 differ at',' '.join('%X:%02X/%02X'%(c,a[c],b[c]) for c in range(0x3C0,0x500) if a[c]!=b[c]))
