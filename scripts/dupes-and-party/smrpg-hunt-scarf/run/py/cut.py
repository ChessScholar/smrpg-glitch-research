from p1 import *
BIG=2000000000
def arm(e):
    h=HK.Hook(e); c=h.findcpu(); assert len(c)==1,c; h.install(c[0][0],[t for t in h.tabs if t[1]==1536]); a,b=h.cnt; a.value=b.value=BIG; return h,a
def written(N,O,s):
    return next((i for i in range(0x7FD,-1,-1) if N[i]!=O[i] and s[i]==N[i]),-1)+1
if __name__=='__main__':
    e=new(); e.load(pickle.load(open('../st/s2','rb'))); O=slot(e,0); N=open('../out/N.bin','rb').read(); print('sums',bagsum(O),bagsum(N),'wins',wins(N,O))
    goslot(e,0); pr(e,'A',2,40); pr(e,'U',2,40); s0=e.save(); h,a=arm(e); png(e,'cf'); e.load(s0)
    e.step('A',1); base=e.save(); fr=None
    for k in range(6):
        e.step('',1); s=slot(e,0)
        if s!=O: fr=k; break
    print('slot changes in frame',fr,'after A')
    e.load(base); e.step('',fr); b2=e.save()
    for n in range(4000,16000,500):
        e.load(b2); a.value=n; e.step('',1); a.value=BIG; s=slot(e,0); print(n,'%X'%written(N,O,s),'ok' if (sum(s[:0x7FC])+s[0x7FC]+256*s[0x7FD])&0xFFFF==0xFFFF else '-',end=' | ')
