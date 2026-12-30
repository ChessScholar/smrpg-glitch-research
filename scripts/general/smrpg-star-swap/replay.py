"""replay TAG SWAP WAIT : load save state, press ONLY the logged buttons, finish the level-up, compare. Writes no game memory."""
from kill import *
tag,sw,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=json.load(open('../out/run_%s_s%d_w%d.json'%(tag,sw,w)))
e=emu(tag); e.load(state(tag,29)); st=lambda:{n:bytes(e.wram[S+k*20:S+k*20+20]) for k,n in enumerate(NAMES)}
b=st(); 
for d,n in L: e.step(d,n)
order=list(e.iram[0x33:0x38]); g=ex(e,4)-(b['Mallow'][10]|b['Mallow'][11]<<8); f=e.frame
for i in range(150):
    if e.flag(0x7076,0): e.step('',20)
    else:
        press(e,'A',2,28)
        if i in (30,33,36,40): shot(e,'../out/lv_%s%d_%d.png'%(tag,sw,i))
    if i>70 and controllable(e): break
a=st(); u=lambda c,o:c[o]|c[o+1]<<8
print(tag,'swap',sw,'wait',w,'order',order,'exp+',g,'frames',f,'final exp+',u(a['Mallow'],10)-u(b['Mallow'],10))
for n in NAMES:
    x,y=b[n],a[n]
    if x[0]!=y[0]: print('  %s lv%d->%d maxhp%+d  bytes5-9 %s  moves %s->%s'%(n,x[0],y[0],u(y,3)-u(x,3),[y[i]-x[i] for i in range(5,10)],x[16:].hex(),y[16:].hex()))
