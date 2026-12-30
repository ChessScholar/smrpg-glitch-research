# save pairs whose OLD file is from before a join and whose NEW file already has the member. offline only
import glob,os,sys
B='C:/SMRPG/glitch-research/save-reset-2026-12-24/saves/jp19/'
F=[]
for f in sorted(glob.glob(B+'*.srm')):
    b=open(f,'rb').read()
    for s in range(4):
        d=b[s*0x800:s*0x800+0x7FE]
        if d[0]!=255 and (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8): F.append((os.path.basename(f)[:-4],d)); break
print(len(F),'valid saves'); room=lambda d:d[0x3C0]|d[0x3C1]<<8
for n,d in F:
    if n[:3] in('000','001','002','020','021') or room(d) in (0x31,0x10): print(n[:26],'room',hex(room(d)),'party',d[0x3C2],list(d[0x3C3:0x3C8]),'coins',d[0xAF]|d[0xB0]<<8,'pos',d[0x3D0:0x3D6].hex(' '),'7081.6',d[0x471]>>6&1)
US=52*1364/1324/21.477272
S={n[:3]:d for n,d in F}
def ana(o,n):
    x,y=S[o],S[n]; print('--- new',n,'over old',o,'rooms',hex(room(y)),hex(room(x)))
    pre=sum(y[:0x3C8])-sum(x[:0x3C8]); print('  sum of new minus old, bytes 0-3C7:',pre)
    df=[i for i in range(0x3C8,0x480) if x[i]!=y[i]]; print('  differing bytes 3C8-47F:',' '.join('%X:%02X>%02X'%(i,x[i],y[i]) for i in df))
    # equal stretches a cut can live in, before the first flag byte 430
    edge=[0x3C8]+[i+1 for i in df if i<0x430]+[0x431]; acc=pre
    st=0x3C8
    for i in df+[0x480]:
        if st>0x430: break
        e=min(i,0x430); print('   cuts %X-%X: %d cuts %.0f us, prefix off by %d'%(st,e,e-st+1,(e-st+1)*US,acc))
        if i<0x480: acc+=y[i]-x[i]
        st=i+1
for o in ('000','001'):
    same=[n for n in S if room(S[n])==room(S[o]) and S[n][0x3C2]>=2]; print('old',o,'same-room later saves:',same)
for o,n in [a.split('-') for a in sys.argv[1:]]: ana(o,n)
