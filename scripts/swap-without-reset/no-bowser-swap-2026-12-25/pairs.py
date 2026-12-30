"""early file (1-2 members) saved over a later file without Bowser: cuts between the party list and the first story byte that matters"""
import glob,os
B='C:/SMRPG/glitch-research/save-reset-2026-12-24/saves/jp19/'
S={}
for f in sorted(glob.glob(B+'*.srm')):
    b=open(f,'rb').read()
    for s in range(4):
        d=b[s*0x800:s*0x800+0x7FE]
        if d[0]!=255 and (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8): S[os.path.basename(f)[:3]]=(os.path.basename(f)[4:-4],d); break
bit=lambda d,a,b:d[0x3F0+a-0x7000]>>b&1
for k in sorted(S)[:18]:
    n,d=S[k]; print(k,n[:26].ljust(26),'room %03X'%(d[0x3C0]|d[0x3C1]<<8),'party',list(d[0x3C3:0x3C3+d[0x3C2]]),'coins',d[0xAF]|d[0xB0]<<8,'Swap',bit(d,0x7062,2),'Mallow 7081.6',bit(d,0x7081,6),'Geno 7083.6',bit(d,0x7083,6),'706E.4',bit(d,0x706E,4),'3D4',hex(d[0x3D4]))
def main():
    R=[]
    for o in ('011','012','013','014','015'):
        for n in ['%03d'%i for i in range(0,11)]:
            if n not in S or o not in S or S[n][1][0x3C2]>2: continue
            x,y=S[o][1],S[n][1]; df=[i for i in range(0x3C8,0x45E) if x[i]!=y[i]]; st=0x3C8
            for i in df+[0x45E]:
                w=i-st+1; off=(sum(y[:st])-sum(x[:st]))
                if w>=8: R.append((w,n,o,st,i,off))
                st=i+1
    R.sort(reverse=True)
    for w,n,o,a,b,off in R[:26]: print(n,'over',o,'cuts %X-%X = %d, %.0f us, new sum minus old %d'%(a,b,w,w*2.494,off))
if __name__=='__main__': main()
