"""again.py : take real saves made by v.py, load them, hold Up and tap B by hand until the menu opens, save, twice in a row. does the camera stay?"""
from v import *
cam_=lambda q:(q[0x3CF],round(sg(q[0x3D8]|q[0x3D9]<<8)/16,2),round(sg(q[0x3E0]|q[0x3E1]<<8)/16,2))
def reload(e,room,q,rng):
    if not enter2(e,q,room,rng): return None
    if jump(e,room,'U',rng,300,False) is None: return None
    return saveto(e,3)
def enter2(e,q,room,rng):
    card(e,[q]); tofs(e); e.step('A',2)
    for i in range(300):
        e.step('U',1)
        if i>150 and e.room()==room and mode(e)==0xC0: break
    return True
def w1(a):
    fn,seed=a; rng=random.Random(seed); J,R=pickle.load(open(fn,'rb')); room=J[0]; e=new(); T=time.time(); G={}
    for r in R:
        if r[0]=='ok': G.setdefault(cam_(r[3]),r[3])
    cnt=Counter(cam_(r[3]) for r in R if r[0]=='ok'); out=[]
    for c,n in cnt.most_common(3):
        q1=[]; q2=[]
        for i in range(5):
            if time.time()-T>50: break
            q=reload(e,room,bytes(G[c]),rng); q1.append((cam_(q),'%02X'%q[0x3D4]) if q else None)
            if q and i<3: z=reload(e,room,q,rng); q2.append((cam_(z),'%02X'%z[0x3D4]) if z else None)
        out.append((c,n,q1,q2))
    return J,out
if __name__=='__main__':
    from multiprocessing import Pool
    F=[os.path.join(H,'out','v_'+x+'.pkl') for x in sys.argv[1:]]
    with Pool(8) as p:
        for J,out in p.imap(w1,[(f,3) for f in F]):
            print('%03X %s %s+B(%s)'%J[:4])
            for c,n,a,b in out: print('   file %s (%d saves) -> after load+jump %s -> again %s'%(c,n,' '.join('%g,%g[%s]'%(x[0][1],x[0][2],x[1]) if x else 'none' for x in a),' '.join('%g,%g[%s]'%(x[0][1],x[0][2],x[1]) if x else 'none' for x in b)))
