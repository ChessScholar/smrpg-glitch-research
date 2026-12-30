from r2 import *
O=D['014']; print('need',0); e.load(pickle.load(open('../out/t5.st','rb')))
e.step("",60); c=corner(); ok=lowhop(); q=saveto(3)
sm=(sum(q[:0x7FC])&0xFFFF)^0xFFFF==q[0x7FC]|q[0x7FD]<<8
print('corner',c,ok,'valid',sm,'LV',q[0],'coins',q[0xAF]|q[0xB0]<<8)
r=[c for c in range(1,0x7FC) if sum(q[:c])==sum(O[:c])]; lo=[c for c in r if 0xC0<=c]; print('direct sum: works at',hex(lo[0]),'to',hex([c for c in lo if c-lo[0]==lo.index(c)][-1]),len(lo))
m=bytearray(b'\xff'*0x8000)
for s,b in((0,O),(1,q),(2,O)): m[s*0x800:s*0x800+0x7FE]=b[:0x7FE]
m[0x7FE]=1; m[0x7FF]=CARD[0x7FF]; m[0xFFE]=0; open('../../web/newpair.srm','wb').write(m); open('../out/newpair.srm','wb').write(m)
