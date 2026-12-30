# buttons: save at the block with the fake member, power cycle, load, compare; then sleep again after the reload
from fm import *
t=sys.argv[1]; e=emu(t); sv=pickle.load(open(os.path.join(OUT,'s3_%s_fake.st'%t),'rb')); e.load(sv); a=inv(e); pa=party(e); p0=e.pos(); ok=0; T=time.time()
for seq in [[(d1,n1),(d2,n2)] for d1 in ('','R','D') for n1 in (0,2,4) for d2 in ('','UL','U','L') for n2 in ((0,) if not d2 else (6,12))]:
    if time.time()-T>40: break
    e.load(sv)
    for d,n in seq:
        if d and n: e.step(d,n)
    e.step('',4); p=e.pos()
    if not (44<=p[0]<=52 and 112<=p[1]<=121): continue
    for i in range(40): e.step('U'+('B' if i<16 else ''))
    e.step('',120)
    if e.wram[0xB]==0xC3: ok=1; break
print(t,'from',p0,'save menu',ok,'at',p,flush=True)
if ok:
    m0=bytes(e.bwram[:0x2000])
    for k in range(6):
        e.step('A',2); e.step('',70); m1=bytes(e.bwram[:0x2000])
        if m1!=m0: break
    e.step('',200); q=boot_checkpoint(e,bytes(e.bwram)); e.step('',60); b=inv(e)
    print('  saved after A x%d, reloaded'%(k+1),q,'party',pa,'->',party(e),'swap flag',e.bwram[0x3062]>>2&1,'stats+bags',diff(a,b),'3041=%02X'%e.iram[0x41],flush=True); pickle.dump(e.save(),open(os.path.join(OUT,'s3_%s_reloaded.st'%t),'wb'))
    aa,bb,k=open(os.path.join(OUT,'inn_JP.txt')).read().split()
    e.step('R',int(bb)); e.step(k,5); e.step('',4); ok=inn(e); print('  inn after reload',ok,'changed',diff(b,inv(e)),flush=True)
