from m2 import *
import random
N=open('../out/U_N.bin','rb').read(); e=new(None); R=random.Random(int(sys.argv[1])); t0=time.time() if 'time' in globals() else 0
import time; t0=time.time(); same=0; tot=0
kinds=[('slip UL',lambda i,a,b:'UL' if a<=i<a+b else 'U'),('slip UR',lambda i,a,b:'UR' if a<=i<a+b else 'U'),('let go',lambda i,a,b:'' if a<=i<a+b else 'U'),('B pressed',lambda i,a,b:'UB' if a<=i<a+b else 'U'),('Y held',lambda i,a,b:'UY')]
while time.time()-t0<45:
    for nme,k in kinds:
        a,b=R.randint(0,110),R.randint(3,20); boot(e,[N]); loadslot(e); e.step('',180); ok=None
        for i in range(700):
            e.step(k(i,a,b),1)
            if mode(e)==0xC3: break
        else: print(nme,a,b,'no menu',e.pos()); continue
        e.step('',90); S=saveto(e,3); tot+=1; d=ds(N,S); same+=d==''; 
        if d: print(nme,a,b,d[:150])
print('same',same,'of',tot)
