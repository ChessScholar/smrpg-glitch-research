# FORCED: party list poked, then menu open/close, then a night at the inn (buttons)
from fm import *
t=sys.argv[1]; e=emu(t); a,b,k=open(os.path.join(OUT,'inn_JP.txt')).read().split()
for l in ((0,4,0),(0,6,0),(0,5,0),(0,7,0)):
    e.load(state(t,15)); setparty(e,l)
    for i,c in enumerate((6,4,7,0xB)): e.wram[S+0x79+i]=c
    for i,c in enumerate((0x50,0x51,0x52,0x53)): e.wram[S+0x65+i]=c      # gear 2-5, for number 5
    e.wram[S+1]=1; v0=inv(e)                                             # Mario hurt, so a heal shows
    e.step('X',2); e.step('',120); m=e.wram[0xB]; shot(e,os.path.join(OUT,'s1_%s_%d_menu.png'%(t,l[1])))
    for _ in range(3):
        e.step('B',2); e.step('',70)
        if e.wram[0xB]!=0xC3: break
    v1=inv(e); print(t,l,'menu opened %02X closed %02X'%(m,e.wram[0xB]),'| menu alone changed',diff(v0,v1),flush=True)
    e.step('R',int(b)); e.step(k,5); e.step('',4); ok=inn(e); v2=inv(e)
    print('   inn',ok,'control back',controllable(e),'room %03X'%e.room(),'party',party(e),'| changed',diff(v1,v2),flush=True)
    if l[1]==6: pickle.dump(e.save(),open(os.path.join(OUT,'s1_%s_6.st'%t),'wb'))
