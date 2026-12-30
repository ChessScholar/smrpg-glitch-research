from r2 import *
items=lambda:list(e.wram[0x1F882:0x1F8A0]); nz=lambda l:[hex(x)[2:] for x in l if x!=255]; O=D['014']; need=lambda:sum(O[:0x3C0])-sum(e.wram[0x1F800:0x1FBC0])
print('need',need()); e.load(pickle.load(open('../out/t3.st','rb'))); n=[0]
def s(k,w=40):
    P(k,w); n[0]+=1; shot(e,'../out/h%d.png'%n[0]); print(n[0],k,nz(items()),need(),e.wram[0x929],e.wram[0x92A])
for k in ['A','R']+['D']*9+['A','A']: s(k)
pickle.dump(e.save(),open('../out/t4.st','wb'))
