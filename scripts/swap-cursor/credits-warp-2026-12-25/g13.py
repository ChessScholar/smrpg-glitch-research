# written steps 13 to 16 played as written, after a real reload: first a miss, go back one screen, come in again, X at n frames after first light
from nav import *
want=[int(x) for x in sys.argv[1:]]; e=emu('JP'); T=time.time(); e.load(pickle.load(open(os.path.join(OUT,'retry_04A.st'),'rb')))
def p(k,n=1,w=9):
    for _ in range(n): e.step(k,3); e.step('',w)
def last(): p('X',1,110); p('D',6,14); p('A',1,110); p('R',1,14); p('D',154); p('L',1,14); p('A',1,16); p('R',1,14); p('D',69); p('A',1,45); p('B',1,80); p('B',1,80)
def lum():
    e.grab=True; e.step('',1); e.grab=False; raw,w,h,q=e.last; return sum(((raw[y*q+2*x]|raw[y*q+2*x+1]<<8)>>5&63) for y in range(0,h,8) for x in range(0,w,8))
e.step('',25); last(); e.step('',60); print('miss: room %03X'%e.room(),'free',controllable(e),e.pos(),flush=True)
for d in ('L','UL','DL'):
    s=e.save(); e.step(d,40); e.step('',150)
    if e.room()==0x4B: break
    e.load(s)
print('back on the first screen: %03X'%e.room(),e.pos()); st=e.save()
for n in want:
    e.load(st); 
    for i in range(6):
        goto(e,880,584,6,60)
        if e.room()!=0x4B: break
        e.step('DR',8)
        if e.room()!=0x4B: break
    # room changed: wait for the first light
    k=0
    while lum()==0 or k<5: 
        k+=1
        if k>200: break
    e.step('',n-1); last(); e.step('',30); print('X at %d after first light: room %03X'%(n,e.room()),'dark frames',k,round(time.time()-T),flush=True)
