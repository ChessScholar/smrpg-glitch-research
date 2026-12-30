from sl import *
def ds(a,b,n=40):
    r=[i for i in range(0x7FC) if a[i]!=b[i]]
    return ' '.join('%X:%02X>%02X'%(i,a[i],b[i]) for i in r) if len(r)<=n else '%d bytes differ'%len(r)
def one(e,d,wait,t=3,key='U'):
    """load d from slot 1, wait, hold Up until the save menu opens, save into slot t"""
    boot(e,[d]); loadslot(e); e.step('',180); f0=e.frame; e.step('',wait) if wait else None
    for i in range(700):
        e.step(key,1)
        if mode(e)==0xC3: break
    else: return None,None
    g=e.frame-f0; e.step('',60); return saveto(e,t),g
if __name__=='__main__':
    e=new(None); d=bytes(srm(31)); 
    A,g=one(e,d,0); print('menu after',g); png(e,'m2',2); print('preset > resave',ds(d,A)); open(os.path.join(H,'out','mon_A.bin'),'wb').write(A)
    for w in (0,3,7,33,60,97,150,331):
        N,g=one(e,A,w); print('wait',w,'menu after',g,'| diff',ds(A,N) if N else None,flush=True)
