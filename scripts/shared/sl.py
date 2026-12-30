from fs import *
import random
def cs(d): d=bytearray(d); t=(sum(d[:0x7FC])&0xFFFF)^0xFFFF; d[0x7FC]=t&255; d[0x7FD]=t>>8; return bytes(d[:0x7FE])
def boot(e,slots,last=0):
    card(e,slots,last); e.step('',400)
    for i in range(6): pr(e,'S',2,60)
def goslot(e,s):
    R,C=1+s//2,s%2
    for _ in range(8):
        r,c=e.wram[0x92A],e.wram[0x929]
        if (r,c)==(R,C): return True
        pr(e,('D' if r<R else 'U') if r!=R else ('R' if c<C else 'L'),4,30)
    print('cursor stuck',e.wram[0x929],e.wram[0x92A],s); return False
def saveto(e,t):
    goslot(e,t); used=e.bwram[t*0x800]!=0xFF; pr(e,'A',2,30)
    if used: pr(e,'U',2,20); pr(e,'A',2,30)
    e.step('',40); return bytes(e.bwram[t*0x800:t*0x800+0x7FE])
def loadslot(e,s=0): goslot(e,s); e.step('A',2)
def hop(e,hold='U',lim=500,per=7,ph=0):
    """mash B, hold a direction, until the save menu opens"""
    r=e.room()
    for f in range(lim):
        e.step(hold+('B' if (f-ph)%per<3 and f>=ph else ''))
        if mode(e)==0xC3 and e.iram[0x30]==r&255 : e.step('',60); return f
    return None
def resave(e,d,t=3,hold='U',ph=0,per=7,wait=0):
    """load file d from slot 1, mash onto the block, save to slot t"""
    boot(e,[d]); loadslot(e,0); e.step('',150+wait)
    f=hop(e,hold,500,per,ph)
    return saveto(e,t) if f is not None else None
def diff(a,b): return ' '.join('%X:%02X>%02X'%(i,a[i],b[i]) for i in range(0x7FC) if a[i]!=b[i])
def wins(N,O):
    """list of runs of passing cuts (mixed file differs from both)"""
    D=0; ok=[]; last=max(i for i in range(0x7FC) if N[i]!=O[i]); first=min(i for i in range(0x7FC) if N[i]!=O[i])
    for c in range(1,0x7FD):
        D+=N[c-1]-O[c-1]
        if D%65536==0 and first<c<=last: ok.append(c)
    R=[]
    for c in ok:
        if R and R[-1][1]==c-1: R[-1][1]=c
        else: R.append([c,c])
    return [('%X-%X'%tuple(r),r[1]-r[0]+1) for r in R]
