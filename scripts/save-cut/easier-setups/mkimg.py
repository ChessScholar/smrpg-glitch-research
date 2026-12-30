# mkimg.py out late early : slot1=late, slot2=early, slot3=late (spare), slot4 empty; last-used slot = 2
import sys,glob
B='C:/SMRPG/glitch-research/save-reset-2026-12-24/saves/jp19/'
def f(n):
    b=open(glob.glob(B+n+' *')[0],'rb').read()
    for s in range(4):
        d=b[s*0x800:s*0x800+0x800]
        if d[0]!=0xFF and (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8): return d[:0x7FE],s,sum(1 for i in range(4) if b[i*0x800]!=0xFF)
l,e=f(sys.argv[2]),f(sys.argv[3]); b=bytearray(b'\xff'*0x8000)
b[0x2000:]=bytes(0x6000)
for s,d in((0,l[0]),(1,e[0]),(2,l[0])): b[s*0x800:s*0x800+0x7FE]=d
b[0x7FE]=1;b[0x7FF]=0;b[0xFFE]=0
open('img/'+sys.argv[1],'wb').write(b); print('late slot/used',l[1:],'early',e[1:], 'tail bytes orig')
