# buttons only after the poke: 7E:09F0=A5, random play from every save state, report any change + coverage
from lab import *
import random,sys
e=emu(sys.argv[1]); random.seed(int(sys.argv[2])); tot=dict(battle=0,menu=0,rooms=0,map=0); hits=[]
for i in range(54):
    try: e.load(state(sys.argv[1],i))
    except Exception: continue
    e.wram[0x9F0]=0xA5; r=e.room(); b=m=False; R={r}; hold=''
    for k in range(500):
        if e.in_battle(): b=True; hold='A' if k%2 else ''
        else: hold=random.choice(['R','L','U','D','RD','RU','LD','LU'])+random.choice(['','B','Y','','A']) if random.random()>.04 else 'X'
        e.step(hold,random.choice((2,6,16,30))); e.step('',2)
        if e.wram[0xB]: m=True
        R.add(e.room())
        if e.wram[0x9F0]!=0xA5: hits.append((i,k,e.room(),hex(e.wram[0x9F0]),bytes(e.wram[0x9E4:0x9F2]).hex(),hex(e.ev(0x70DE)),hex(e.ev(0x70DF)))); break
    tot['battle']+=b; tot['menu']+=m; tot['rooms']+=len(R)-1
print(tot); print(*hits,sep='\n')
