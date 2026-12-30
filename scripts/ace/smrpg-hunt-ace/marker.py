from play import *
seen,res=pickle.load(open(OUT+'/walk1.pkl','rb'))
for l in (25,16,9,20):
    e.load(seen[l][0]); e.wram[0x33FE]=0x5A; e.wram[0x33FF]=0xA5; before=KEY(e); ok=enter(e); e.step('',200)
    print('world map %d -> room %03X'%(l,e.room()),'marker after',bytes(e.wram[0x33FE:0x3400]).hex(),'| flags',before,'->',KEY(e))
