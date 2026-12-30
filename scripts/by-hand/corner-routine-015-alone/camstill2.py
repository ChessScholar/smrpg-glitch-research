"""real pictures: how many pixels does the room scroll between Mario first visible, landing, and the menu opening?"""
import sys; sys.argv=['x','1','1','LUL']
from cam3h import *
def pic():
    e.grab=True; e.step(K); e.grab=False; raw,w,h,p=e.last; return [raw[y*p:y*p+2*w] for y in range(h)],w,h
def shift(a,b):
    A,w,h=a; B,_,_=b; best=None
    for dy in range(-12,13):
        for dx in range(-24,25):
            s=n=0
            for y in range(20,h-20,9):
                if 0<=y+dy<h:
                    for x in range(30,w-30,7):
                        n+=1; s+=A[y][2*x:2*x+2]==B[y+dy][2*(x+dx):2*(x+dx)+2]
            if n and (best is None or (s/n,-abs(dx)-abs(dy))>(best[0],-abs(best[1])-abs(best[2]))): best=(s/n,dx,dy)
    return 'match %.2f shift x %d y %d'%best
for name in('card_ON.bin','card_sloppy1.bin'):
    b=open('../out/'+name,'rb').read()
    for who,P in(('old',b[0:0x7FE]),('new',b[0x800:0xFFE])):
        for at in(243,247):
            m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); K='U'; S={}
            for f in range(at+25):
                K='U'+('B' if at<=f<at+6 else '')
                if f in(150,190,236,at+24): S[f]=pic()
                else: e.step(K)
            k=sorted(S); print(name,who,'B at',at,'| before landing:',shift(S[k[0]],S[k[2]]),'| mid-air:',shift(S[k[1]],S[k[2]]),'| landing to block hit:',shift(S[k[2]],S[k[3]]))
