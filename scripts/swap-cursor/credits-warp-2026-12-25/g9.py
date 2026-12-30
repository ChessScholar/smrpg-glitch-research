# exact moment for the last X at Tadpole Pond's second screen, counted from things a person can see. arg: extra frames the direction is held after the room changes
from nav import *
G=os.path.join(OUT,'guide'); H0=int(sys.argv[1]); e=emu('JP'); T=time.time(); LOG,MARK=pickle.load(open(os.path.join(OUT,'full2_a.pkl'),'rb')); s,=pickle.load(open(os.path.join(G,'enter04A.st'),'rb')); e.load(s); b,c=LOG[1471]
print('direction',b); 
while e.room()==0x4B: e.step(b,1)
if H0: e.step(b,H0)
def lum():
    e.grab=True; e.step('',1); e.grab=False; raw,w,h,p=e.last; return sum(((raw[y*p+2*x]|raw[y*p+2*x+1]<<8)>>5&63) for y in range(0,h,8) for x in range(0,w,8))
base=e.save(); L=[lum() for _ in range(140)]; mx=max(L); first=next(i for i,v in enumerate(L) if v>0 and i>5 and all(q>0 for q in L[i:i+3])) ; full=next(i for i,v in enumerate(L) if v>=mx*.97 and i>first)
print('brightness',[(i,L[i]) for i in range(0,80,3)],'first light',H0+first,'full bright',H0+full,'position',e.pos())
for f in (first+3,full): e.load(base); e.step('',f); shot(e,os.path.join(G,'c_tad_%d.png'%f))
hit=[]; res=[]
for k in range(40,215):
    if time.time()-T>50: print('time',k); break
    e.load(base); e.step('',k); e.step('X',2); e.step('',60); m=e.wram[0xB]==0xC3; v=e.iram[0xCE]; res.append((H0+k,m,'%02X'%v))
    if v==0x8C and m: hit.append(H0+k)
print('menu opens from frame',next((r[0] for r in res if r[1]),None),'| X frames that latch 8C',hit,round(time.time()-T))
