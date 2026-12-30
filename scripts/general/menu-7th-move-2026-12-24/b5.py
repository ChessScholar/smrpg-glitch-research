# step 2, corrected: the menu builds the list from its own copy (move bytes at +20), so the moves are edited there
from mb import *
def openm(ids,hps,fp=99):
    e.load(state(tag,near)); w[S+0xB1]=w[S+0xB2]=fp; v=sum(1<<i for i in ids)
    for i in range(4): w[SPOT[2]+0x20+i]=v>>(8*i)&255; w[S+36+i]=v>>(8*i)&255
    for i,q in enumerate(hps): setc(i,q)
    for b,c in (('U',20),('A',90),('D',20),('D',20),('A',60),('U',20)): press(e,b,2,c)
    return w[0x2940+w[0x92A]]
def quick(): 
    for _ in range(6):
        if w[0xB]==0xC0: break
        press(e,'B',2,60)
    e.step('',60); return w[0xB]==0xC0
def norm(s): b=bytearray(s['S']); b[36:40]=b'\0'*4; return dict(s,S=bytes(b))
if __name__=='__main__':
    up=int(sys.argv[2]) if len(sys.argv)>2 else 1; H=(100,100,100); act=None
    openm(list(range(6))+[24],H); press(e,'A',2,60); [press(e,'U',2,20) for _ in range(up)]; quick(); base=norm(snap()); act=list(e.iram[0x33:0x36])
    print(tag,'target',NAMES[act[2-up]],'all at 100 HP; "copy" = the menu copy of that target, offset:old>new'); B=SPOT[2-up]
    for x in range(6,27):
        sp=openm(list(range(6))+[x],H); press(e,'A',2,60); [press(e,'U',2,20) for _ in range(up)]
        c0=bytes(w[0xFA00:0xFC00]); press(e,'A',2,90); c1=bytes(w[0xFA00:0xFC00]); a=quick(); d=diff(base,norm(snap())); d['S']=[q for q in d.get('S',[]) if q[:3]!='0B1']
        ch=['%s%02X:%02X>%02X'%('' if 0<=0xFA00+i-B<0x80 else 'OTHER %04X+'%(0xFA00+i&0xFF80),(0xFA00+i)&0x7F,p,q) for i,(p,q) in enumerate(zip(c0,c1)) if p!=q and i!=0x0C]
        print('%2d %-11s%s FP-%-2d HP %s%s%s%s | %s'%(x,SP[x],'' if sp==x else ' WRONG MOVE %d'%sp,99-w[S+0xB1],[hp(k)[0] for k in act],'' if a else ' STUCK','' if controllable(e) else ' CANNOT WALK',' CHANGED '+str(d) if any(d.values()) else '',' '.join(ch)),flush=True)
    print('%.0fs'%(time.time()-T0))
