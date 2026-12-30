"""how many reset positions can pass over an all-FF slot, for real saves. Works on collected wait files."""
import sys
b=open(sys.argv[1],'rb').read(); n=0x7FF; W={b[i]:b[i+1:i+n] for i in range(0,len(b),n)}
y=W[0]; run=best=0; at=None
for c in range(0x3C8,0x453):
    run=run+1 if y[c]==0xFF else 0
    if run>best: best,at=run,c
print('longest run of FF bytes in the new save between 3C8 and 452:',best,hex(at) if at else '-')
print('new bytes 3C0-3D4:',y[0x3C0:0x3D5].hex(' '))
vals={}
for w,y in W.items(): vals.setdefault((y[0x3D4],y[0x40A]),[]).append(w)
print('waits',len(W),'different (3D4,40A) pairs',len(vals))
# sum change needed at each cut, over all waits: how many distinct totals could ever be reached at one card state
need={}
for w,y in W.items():
    t=sum(y[:0x3C8])
    for c in range(0x3C8,0x453): need.setdefault((-(t+0xFF*(0x7FC-c))+32768)%65536-32768,set()).add((c,w)); t+=y[c]
best=sorted(((len(v),k) for k,v in need.items()),reverse=True)[:8]; print('most (cut,wait) pairs one sum change can serve:',[(n,k,sorted(need[k])[:4]) for n,k in best])
