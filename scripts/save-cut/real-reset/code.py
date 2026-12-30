import re
from d65 import dis
rj=open('jp.sfc','rb').read(); ru=open('us.sfc','rb').read()
def d(r,a,n,m=1,x=0): return dis(r,a,n,m,x,out=1)
i=rj.find(bytes.fromhex('ae1030e03030d0034c907f60')); print('check at',hex(0xC00000+i)); print(d(rj,0xC00000+i-14,30))
# callers: JSR/JSL to a start near the check
for s in range(i-14,i+1):
    lo=bytes([0x20,s&255,s>>8]); ll=bytes([0x22,s&255,s>>8,0xC0])
    c=['%06X JSR'%(0xC00000+m.start()) for m in re.finditer(re.escape(lo),rj[:0x10000])]+['%06X JSL'%(0xC00000+m.start()) for m in re.finditer(re.escape(ll),rj)]
    if c: print('callers of C0:%04X'%s,c[:10])
print('--7F90'); print(d(rj,0xC07F90,40))
print('--menu NMI C3:00DF JP'); print(d(rj,0xC300DF,90))
k=ru[0x34FDE:0x34FF0]; j=rj.find(k[:10],0x30000,0x40000); print('--save call JP',hex(0xC00000+j)); print(d(rj,0xC00000+j,60))
print('--copy JP'); print(d(rj,0xC34C16,50,0,0))
