# one reset: for every preset pair, how many cuts share one checksum offset (offset can be fixed by a trade; 3D4 = bob is left free)
from pl import *
from collections import defaultdict
def zone(a,o,end):
    x,y=S[a],S[o]; n=size(x); st=next(c for c in range(0x3C3,0x3C9) if x[0x3C3:0x3C3+n]==(x[0x3C3:c]+y[c:0x3C8])[:n] if c>=0x3C3)
    return st,end
def groups(a,o,end):
    x,y=S[a],S[o]; st,en=zone(a,o,end); same=x[0x3C0:0x3C2]==y[0x3C0:0x3C2]; pos=x[0x3C8:0x3D3]==y[0x3C8:0x3D3]
    d=sum(x[:st])-sum(y[:st]); G=defaultdict(list)
    for c in range(st,en+1):
        if pos or c>=0x3E8: G[(d,c>0x3D4)].append(c)
        if c<en+1 and c!=0x3D4: d+=x[c]-y[c]
    return st,same,pos,G
def run(news,olds,end,tag):
    R=[]
    for a in news:
        for o in olds:
            st,same,pos,G=groups(a,o,end)
            for (d,bob),cs in G.items(): R.append((len(cs),a,o,d,bob,same,pos,'%X-%X'%(cs[0],cs[-1])))
    R.sort(key=lambda q:-q[0]); print(tag,'| hard limit cuts',end-0x3C3+1,'%.0f us'%((end-0x3C3+1)*US)); seen=set(); k=0
    for r in R:
        if r[1:3] in seen: continue
        seen.add(r[1:3]); print('  %s over %s: %d cuts %.0f us, trade must add %+d, bob %s, same room %s, same block spot %s, %s'%(r[1],r[2],r[0],r[0]*US,-r[3],'must match' if r[4] else 'free',r[5],r[6],r[7])); k+=1
        if k>=16: break
    return R
if __name__=='__main__':
    sw=[n for n in S if size(S[n])<=3]; late=[n for n in S if fl(S[n],0x7062,2)]
    run(sw,late,0x452,'SWAP with 3 or fewer (needs any post-Bowser file)')
    run([n for n in S if size(S[n])<=2 and n!='000'],['011','012','013','014','015'],0x45D,'GENO SKIP (no post-Bowser file)')
