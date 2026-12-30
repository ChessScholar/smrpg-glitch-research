# arg save: with the AF word prepared (FFF9), save at Moleville, power cycle, reload, last swap at Tadpole Pond
# arg notable: same last swap at Tadpole Pond from the plain card, no table swaps
from hop import *
mode=sys.argv[1]; W1=int(sys.argv[2]); e=emu('JP'); T=time.time(); A=0x3089; W=lambda:'%02X%02X'%(e.bwram[A+1],e.bwram[A])
def tomap():
    s=e.save()
    for d in ('DL','D','L','DR','R'):
        e.step(d,60); e.step('',240)
        if e.wram[0xB]==0xC3: return True
        e.load(s)
    raise SystemExit('stuck')
if mode=='save':
    e.load(pickle.load(open(os.path.join(OUT,'cr4_c.st'),'rb'))); tomap(); print('to Moleville',mapto(e,24,15),W()); enter(e,40); goto(e,496,676,3,500)
    for d in ('','UR','U','R'):
        if e.room()==0x151: break
        e.step(d,24) if d else None; e.step('',30)
    e.step('',150+W1); goto(e,48,117,2,400); e.step('',5)
    for i in range(40): e.step('U'+('B' if i<16 else ''))
    e.step('',150); print('room %03X save menu %02X'%(e.room(),e.wram[0xB])); m0=bytes(e.bwram[:0x2000]); f=fl(e)
    for k in range(6):
        e.step('A',2); e.step('',70)
        if bytes(e.bwram[:0x2000])!=m0: break
    e.step('',200); srm=bytes(e.bwram); print('saved',bytes(e.bwram[:0x2000])!=m0,'before power off',W()); 
    print('slot word %02X%02X'%(srm[0x7C2],srm[0x7C1])); srm=bytearray(srm); srm[A]=srm[A+1]=0xFF; srm=bytes(srm); open(os.path.join(OUT,'cr8.srm'),'wb').write(srm); print('live copy in the battery file set to FFFF; reload',boot_checkpoint(e,srm)); e.step('',60); print('after reload word',W(),'T[64] %04X T[38] %04X'%(tb(e,0x64),tb(e,0x38)),party(e),round(time.time()-T),flush=True)
else: e.load(pickle.load(open(os.path.join(OUT,'card_JP.st'),'rb')))
print('map',leaveinn(e),mapto(e,16,15)); enter(e,40)
for i in range(6):
    goto(e,880,584,6,500); e.step('',60)
    if e.room()==0x4A: break
settle(e); e.step('',60+W1); pickle.dump(e.save(),open(os.path.join(OUT,'cr9_%s_04A.st'%mode),'wb')) if W1==0 else 0; s=e.save()
for i in range(64):
    e.load(s); e.step('',i+1); openswap(e)
    if e.iram[0xCE]==0x8C: break
print('room %03X latched %02X word'%(e.room(),e.iram[0xCE]),W()); print(direct(e,155,226)); closem(e); log=[]; n=0
while n<1500 and time.time()-T<55:
    e.step('',10); n+=10; s=('%03X'%e.room(),'%02X'%e.wram[0xB])
    if not log or log[-1][1:]!=s: log.append((n,)+s)
print(mode,log,e.pos(),round(time.time()-T)); shot(e,os.path.join(OUT,'cr9_%s.png'%mode))
