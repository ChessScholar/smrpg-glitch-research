from probe import *
seen,res=pickle.load(open(OUT+'/walk1.pkl','rb'))
D={}
for l,(p,r,st) in res.items():
    e.load(st); e.step('X',3); e.step('',100)
    if e.wram[0xB]!=0xC3: print('loc',l,'no menu'); continue
    D[r]=(l,p,bytes(e.wram[0xFA80:0x17A80]))
    e.load(st); D[r]+=(bytes(e.bwram[0x2D20:0x3200]),bytes(e.wram[0x3000:0x3400]))
print('rooms dumped',['%03X'%r for r in D]); pickle.dump(D,open(OUT+'/walkdumps.pkl','wb'))
