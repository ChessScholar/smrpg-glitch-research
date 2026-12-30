"""load.py ROOM SRM KEYS : frame by frame after picking the file: does a held direction steer Mario while he drops in?"""
from cam import *
from multiprocessing import Pool
def f(a):
    room,n,k=a; e=new(); d=srm(int(n)) if n!='-' else base_save(room)[0]
    card(e,[d]); tofs(e); e.step('A',2); k=k.replace('-',''); T=[]; m=None
    for i in range(330):
        e.step(k,1); r=raw(e); T.append((i,e.room(),mode(e),e.iram[0x113],r[0]/16,r[1]/16,r[2]))
        if i>150 and e.room()==room and mode(e) not in (0xC0,0) and m is None and T[-2][2]==0xC0: m=i
    return k,T,m
if __name__=='__main__':
    room=int(sys.argv[1],16); J=[(room,sys.argv[2],k) for k in sys.argv[3].split(',')]
    with Pool(12) as p:
        for k,T,m in p.imap(f,J):
            print('HOLD',k or 'nothing','menu at',m,'end xyz',T[-1][4:],'mode %02X'%T[-1][2])
            if k in ('','U'):
                p0=None
                for t in T:
                    q=(t[1],t[2],t[3])
                    if q!=p0 or (190<t[0]<235 and t[0]%3==0): print('    f%d room %X mode %02X btn %02X xyz %.1f %.1f %d'%t)
                    p0=q
