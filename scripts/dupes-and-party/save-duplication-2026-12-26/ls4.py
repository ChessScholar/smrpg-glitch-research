from ls2 import *
def inn(e,t=3):
    for L in ((0x1A1,0x54,0x56,0x60) if e.room()==0x1A2 else (0x54,0x56,0x60)):
        assert to(e,L); calm(e)
    nav(e,lambda e:abs(e.pos()[0]-80)+abs(e.pos()[1]-357)<14,(80,357),maxn=700,jump=False); f=hop(e); assert f is not None,'no hop'; return saveto(e,t)
def garden(e):
    for L in (0x56,0x54,0x1A1): assert to(e,L); calm(e)
if __name__=='__main__':
    e=new(None); ld(e,'ls_grown'); O=inn(e); O2=resave(e,O); open('../out/LS_O.bin','wb').write(O2); print('O saved',O2[0x47E:0x480].hex(),O2[0x64:0x6C].hex(),'%.0fs'%(time.time()-T)); 
    e=new(None); boot(e,[O2]); loadslot(e,0); e.step('',300); garden(e); assert to(e,0x1A2); calm(e); print(st(e),fl(e)); sv(e,'ls_g2')
    v=[(cell_center(q['x'],q['y']),q['z']) for o in R.npcs(0x1A2) for q in o['instances'] if q.get('event')==2391][0]; print('vine',v)
    p=nav(e,lambda e:e.iram[0x113]!=0xFF or e.room()!=0x1A2,v[0],maxn=1500,jump=True); e.step('',200); print('climb',bool(p),st(e),'%.0fs'%(time.time()-T)); png(e,'lc0'); sv(e,'ls_c0')
