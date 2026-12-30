from cam import *
part=int(sys.argv[1]); e=Q(os.path.join(H,'cards/031 Lands End Revisit.srm'),5); e.reent=0; e.files(); e.loadf(1); e.r('',150); e.rn=random.Random(5)
for i in range(900):
    e.r('UR')
    if e.room()==0x10B: break
e.waitf(); e.r('',80); s1=e.save()
for i in range(900):
    e.r('DL')
    if e.room()!=0x10B: break
s=e.save()      # first frame of the hole room, picture still black
def go(plan):
    e.load(s); e.rn=random.Random(9)
    for d,n in plan: e.r(d,n)
    d=plan[-1][0]
    for i in range(700):
        e.r(d)
        if e.mode()==0xC3: break
    else: return 'no menu'
    e.r('',20); b=e.dosave(1); return b[0x3d8:0x3e8].hex()
T={0:[('held',[('DL',1)])]+[('let go, both at %d'%w,[('',w),('DL',1)]) for w in (10,30,40,45,50,55,60,90)],
 1:[('D %d first'%k,[('',80),('D',k),('DL',1)]) for k in (1,2,3,4,6,8,12)]+[('D held from black, L %d late'%k,[('D',38+k),('DL',1)]) for k in (0,4)],
 2:[('L %d first'%k,[('',80),('L',k),('DL',1)]) for k in (1,2,3,4,6,8,12)],
 3:[('run held',[('DLY',1)]),('run D1',[('',80),('DY',1),('DLY',1)]),('run L1',[('',80),('LY',1),('DLY',1)]),('run D3',[('',80),('DY',3),('DLY',1)]),('run L3',[('',80),('LY',3),('DLY',1)]),('only D',[('',80),('D',1)]),('only L',[('',80),('L',1)])]}
for n,p in T[part]: print(n,go(p))
