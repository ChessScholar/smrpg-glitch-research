# state 28 (saved in Land's End L137): walk out to the map with buttons, press A without moving. val poked into 09F0 (-1 = no poke)
from lab import *
import random,sys
tag,val,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
e=emu(tag); e.load(state(tag,28)); random.seed(seed)
if val>=0: e.wram[0x9F0]=val
log=[]; n=0
while e.wram[0x9E5]!=0x25 and n<1500:
    b,k=random.choice(['D','L','DL','LU','DR','R']),random.choice((8,16,30)); e.step(b,k); log.append((b,k)); n+=1
    if e.in_battle(): break
print(tag,val,seed,'steps',n,'map',e.wram[0x9E5],'09F0',e.wram[0x9F0],'battle',e.in_battle())
e.step('',200); seen=[]
for k in range(40):
    if k<6: e.step('A',3)
    e.step('',20)
    s=(e.room(),e.pos(),e.ev(0x70DE))
    if not seen or seen[-1][0]!=s[0] or seen[-1][2]!=s[2]: seen.append(s)
print('   ',tag,val,seed,seen,'end',e.room(),e.pos()); shot(e,'../out/re_%s_%d_%d.png'%(tag,val,seed))
