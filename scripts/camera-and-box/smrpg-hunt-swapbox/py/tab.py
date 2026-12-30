"""tab.py ROOM SRM DIR K0 K1 : load the file, hold DIR from the start, press B (3 frames) at frame k. Prints jump frame, saved height"""
from cam import *
from multiprocessing import Pool
def f(a):
    room,n,dr,ks=a; e=new(); d=srm(int(n)) if n!='-' else base_save(room)[0]
    card(e,[d]); tofs(e); e.step('A',2); e.step(dr,ks[0]); S=e.save(); O=[]
    for k in ks:
        e.load(S); e.step(dr,k-ks[0]); pz=raw(e)[2]; J=None; H=None; t=k
        for i in range(90):
            e.step(dr+('B' if i<3 else ''),1); z=raw(e)[2]
            if J is None and z==104 and pz==0: J=k+i
            if J and mode(e)!=0xC0: H=(k+i,0); break
            pz=z
        if H: e.step('',60); H=(H[0],raw(e)[2]&255)
        O.append((k,J,H,raw(e)[3:] ))
    return O
if __name__=='__main__':
    room=int(sys.argv[1],16); ks=list(range(int(sys.argv[4]),int(sys.argv[5]))); W=12
    with Pool(W) as p: R=sorted(sum(p.map_async(f,[(room,sys.argv[2],sys.argv[3],ks[i::W]) for i in range(W)]).get(45),[]))
    for k,J,H,c in R: print('B@%d jump@%s menu@%s h=%s cam %.1f %.1f'%(k,J,H and H[0],H and '%02X'%H[1],c[0]/16,c[1]/16))
