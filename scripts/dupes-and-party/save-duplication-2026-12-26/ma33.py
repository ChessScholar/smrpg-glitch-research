from ma31 import *
import time
T=time.time()
def counter(e,x=448,y=157):
    if e.room()!=0x2F: to(e,0x2F); calm(e)
    nav(e,lambda e:abs(e.pos()[0]-x)+2*abs(e.pos()[1]-y)<=8,(x,y),maxn=400,jump=False); print('   stand at',e.pos())
if __name__=='__main__':
    e=new(None); ld(e,'m_scene'); counter(e); print('shop',talkshop(e),st(e)); closeshop(e); sv(e,'o_shopped')
    O=blockN(e); O2=resave(e,O); open('../out/MR_O.bin','wb').write(O2)
    print('70xx',O2[0x400:0x406].hex(),'%.0fs'%(time.time()-T))
