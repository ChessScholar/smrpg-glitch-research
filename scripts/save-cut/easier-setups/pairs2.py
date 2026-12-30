# widest cut run when byte 3D4 of the early file (a field-frame counter) is free; nothing else edited
import glob,os
B='C:/SMRPG/glitch-research/save-reset-2026-12-24/saves/jp19/'
F=[]
for f in sorted(glob.glob(B+'*.srm')):
    b=open(f,'rb').read()
    for s in range(4):
        d=b[s*0x800:s*0x800+0x7FE]
        if d[0]!=255 and (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8): F.append((os.path.basename(f)[:-4],d)); break
print('3E0-3E7 of early files:',[(n[:3],d[0x3D4],d[0x3E0:0x3E8].hex()) for n,d in F[:17]])
def runs(e,l,lo,hi):
    best={}
    diff=sum(e[:lo])-sum(l[:lo])
    for k in range(lo,hi+1):
        # cut k = bytes 0..k-1 new
        need=e[0x3D4]-diff
        if 0<=need<=255: best.setdefault(need,[]).append(k)
        diff+=e[k]-l[k]
    return best
def go(tag,fn):
    R=[]
    for en,e in F:
        if e[0x3C2]>3 or e[0x452]>>2&1: continue
        e=fn(e)
        for ln,l in F:
            if not l[0x452]>>2&1: continue
            for v,ks in runs(e,l,0x3C8,0x452).items():
                # longest consecutive
                r=m=1;end=ks[0]
                for a,b in zip(ks,ks[1:]):
                    r=r+1 if b==a+1 else 1
                    if r>m: m,end=r,b
                R.append((m,len(ks),en,ln,v,hex(end-m+1),hex(end),e[0x3C2]))
    R.sort(reverse=True); print(tag,len(R),*R[:12],sep='\n ')
    return R
def f70(e):
    e=bytearray(e)
    for i in(0x3E0,0x3E2,0x3E4,0x3E6): e[i]=0x70
    return bytes(e)
A=go('3E0s as in file',lambda e:e); Z=go('3E0s = 70',f70)
print([r for r in Z if r[2][:3]=='008'][:6])
