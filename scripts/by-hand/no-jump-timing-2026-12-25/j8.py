"""Melody Bay save block. first save after careless walking in the area around the block, Up+B once or mashed; then load, Up + B mashed, save"""
import sys; WHO,SD=sys.argv[1],int(sys.argv[2]); sys.argv=['x','1','1','LUL']
src=open('j4.py').read(); exec(src[src.index('from cam3h'):src.index('C={}')].replace("'../../smrpg-hunt-byhand/out/pad_%s.st'","'../out/tpn_%s.st'").replace("e.room()==16","e.room()==74"))
random.seed(SD*31+7); ri=random.randint; C=Counter(); H=Counter(); mis=Counter(); keep=[]; ov=Counter()
while time.time()-T0<48:
    e.load(s); e.step(random.choice(['L','UL','DL']),ri(10,60))
    for _ in range(ri(0,5)): e.step(random.choice(['U','D','L','R','UL','UR','DL','DR','']),ri(6,40))
    if e.room()!=74 or e.wram[0xB]!=0xC0: mis['walked off']+=1; continue
    way=random.choice(['once','mash','corner']); ok=False
    for _ in range(4):
        if way=='corner': to(ri(600,630),ri(262,285),90); e.step('DR',ri(5,30)); e.step('R',ri(60,110))
        else: to(655+ri(-9,9),266+ri(-2,4),150)
        e.step('',ri(3,40)); p=e.pos()
        if e.wram[0xB]!=0xC0: break
        ok=(mash(lim=200) is not None) if way=='mash' else hop('U',ri(3,10))
        if ok: break
        e.step('',ri(5,30))
    if not ok: mis[way+' no menu at %s'%(p[:2],)]+=1; continue
    e.step('U',60); d=saveto(3); m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2)
    if mash(first=ri(0,120)) is None: mis['reload no menu']+=1; continue
    e.step('U',60); d2=saveto(3); keep.append((way,p,d,d2)); C[(way,fc(d2))]+=1; H['%02X'%d2[0x3D4]]+=1
pickle.dump(keep,open('../out/j8_%s%d.pkl'%(WHO,SD),'wb')); print(WHO,SD,dict(C),dict(H),'misses',dict(mis)); print('  first',[(k[0],k[1],fc(k[2]),fc(k[3])) for k in keep][:12])
