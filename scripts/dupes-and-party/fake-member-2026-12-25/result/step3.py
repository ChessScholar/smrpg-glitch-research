# BUTTONS ONLY from the card: swap 1 (lowest member <> spot 175), swap 2 (middle member <> spot 14), night at the inn
from fm import *
t=sys.argv[1]; e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'card_%s.st'%t),'rb'))); log=[]
def P(k,h=2,w=20): e.step(k,h); e.step('',w); log.append((k,h,w))
def swap(row0,target,name):
    P('X',2,110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        P('D',2,14)
    P('A',2,110)
    for _ in range(row0): P('D',2,10)
    s1=2*e.wram[0x929]+e.wram[0x92A]+1; P('A',2,12); P('R',2,10); r=e.wram[0x92A]; k=0
    while e.wram[0x92A]!=target-3 and k<260: P('D',2,8); k+=1
    a=0xFA80+0x80*target; print('  ',name,'member spot',s1,'Right lands on row',r,'Down x%d'%k,'| byte coming in %02X'%e.iram[0x33+target],'block id %02X'%e.wram[a+1],'its 20 bytes',bytes(e.wram[a+0x10:a+0x24]).hex(),flush=True)
    P('A',2,40); shot(e,os.path.join(OUT,'s3_%s_%d.png'%(t,target)))
    for _ in range(3):
        P('B',2,70)
        if e.wram[0xB]!=0xC3: break
    P('',0,60)
v0=inv(e); swap(1,175,'swap 1'); v1=inv(e); print(t,'after swap 1 party',party(e),'gear 22-25',v1[0x79:0x7D].hex(),'| changed',diff(v0,v1)[:260],flush=True)
swap(0,14,'swap 2'); v2=inv(e); print(t,'after swap 2 party',party(e),'gear 22-25',v2[0x79:0x7D].hex(),'| changed',diff(v1,v2)[:420],flush=True)
pickle.dump(e.save(),open(os.path.join(OUT,'s3_%s_fake.st'%t),'wb'))
a,b,k=open(os.path.join(OUT,'inn_JP.txt')).read().split(); p=e.pos(); e.step('R',int(b)); e.step(k,5); e.step('',4); ok=inn(e); v3=inv(e)
print(t,'inn',ok,'from',p,'party',party(e),'gear 22-25',v3[0x79:0x7D].hex(),'| changed',diff(v2,v3),flush=True)
for i in range(20):
    if controllable(e): break
    e.step('B',2); e.step('',40)
print(t,'control',controllable(e),'mode %02X'%e.wram[0xB]); pickle.dump(e.save(),open(os.path.join(OUT,'s3_%s_inn.st'%t),'wb')); shot(e,os.path.join(OUT,'s3_%s_end.png'%t)); json=__import__('json'); json.dump(log,open(os.path.join(OUT,'s3_%s_log.json'%t),'w'))
