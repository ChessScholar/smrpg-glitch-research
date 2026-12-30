# FORCED: replay save 13's recorded walk into a fight, poke the party list just before it loads, win by pressing A
from fm import *
import json
t=sys.argv[1]; T=time.time(); e=emu(t); P=os.path.join(STATES,'JP_013after.json'); J=json.load(open(P)); print('log keys',list(J),'start',J.get('start'),flush=True)
seq=[(k,c) for k,c in J['log']]; e.load(state(t,13)); f=0; hist=[]; st=None
for k,c in seq:
    for _ in range(c):
        if f%30==0: hist.append((f,e.save())); hist=hist[-6:]
        e.step(k); f+=1
        if e.wram[0xB] not in (0xC0,0xC3): st=f; break
    if st: break
print(t,'fight mode byte %02X at frame'%e.wram[0xB],st,'room %03X'%e.room(),'party',party(e),round(time.time()-T),'s',flush=True)
if not st: raise SystemExit
base,sv=[h for h in hist if h[0]<=st-45][-1]; rest=[]; g=0
for k,c in seq:
    for _ in range(c):
        if base<=g<st: rest.append(k)
        g+=1
# HP 200/200 for Mario and Mallow in every run, control included
N=int(sys.argv[2]); e.load(sv); setparty(e,(0,N,0))
for a in (0x6E,0x6F): e.wram[S+a]=0xFF
for a in (1,3,81,83): e.wram[S+a]=200; e.wram[S+a+1]=0
v0=v=inv(e); seen=0; n=0; K=['A','A','A','A','R','A','A','L']; i=0
for k in rest: e.step(k)
while n<16000 and time.time()-T<54:
    e.step(K[i%8] if seen==2 else 'A',2); e.step('',20); n+=22; i+=1; w=inv(e)
    if w!=v: print('  frame',n,'mode %02X'%e.wram[0xB],diff(v,w),flush=True); v=w
    if w[0x0A:0x0C]!=v0[0x0A:0x0C]: seen=2                       # EXP paid: also try left/right on the bonus screen
    elif e.wram[0xB] not in (0xC0,0xC3) and not seen: seen=1
    if seen and e.wram[0xB]==0xC0 and controllable(e): break
print(t,'number',N,'ended' if e.wram[0xB]==0xC0 else 'STILL IN BATTLE CODE','frames',n,'party',party(e),'room %03X'%e.room(),round(time.time()-T),'s | total',diff(v0,inv(e)),flush=True)
shot(e,os.path.join(OUT,'s2c_%s_%d.png'%(t,N))); pickle.dump(e.save(),open(os.path.join(OUT,'s2c_%s_%d.st'%(t,N)),'wb'))
