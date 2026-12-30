# widest run of cuts with one checksum, for "new" with a bigger party over "old" from before a join. Saves are presets, so bytes that depend on
# the save spot (3C8-42F, 480-4CF) are counted as equal: this is an upper bound, the real windows are smaller or the same.
from sv import load,bit
S={n:load(n)[1][:0x800] for n in range(55)}
vol=set(range(0x3C8,0x430))|set(range(0x480,0x4D0))
# (name, last cut that still leaves the join to come, test on old)
G=[('Mallow 7081.6',0x471,lambda s:not bit(s,0x7081,6)),('Geno 7083.6',0x473,lambda s:not bit(s,0x7083,6)),
   ('Peach wedding 704C.6',0x43C,lambda s:not bit(s,0x704C,6)),('Peach return 705D.5',0x44D,lambda s:not bit(s,0x705D,5)),('Bowser 7053.6',0x443,lambda s:not bit(s,0x7053,6))]
def runs(n,o,hi,lo=0x3C8):
    best=(0,0,0); st=lo
    for c in range(lo,hi+1):       # cut c: bytes below c are new. cuts c and c+1 share a sum if byte c is equal
        if c==hi or (c not in vol and n[c]!=o[c]):
            if c-st+1>best[0]: best=(c-st+1,st,c)
            st=c+1
    return best
for nm,hi,t in G:
    L=[]
    for a in S:
        for b in S:
            if a==b or not t(S[b]) or t(S[a]): continue
            if S[a][0x3C2]<=S[b][0x3C2]: continue
            r=runs(S[a],S[b],hi); L.append((r[0],'%03d over %03d'%(a,b),'%03X-%03X'%r[1:],'size %d over %d'%(S[a][0x3C2],S[b][0x3C2])))
    L.sort(reverse=True); print(nm); [print('   ',x) for x in L[:6]]
    # one-hit routes: size>=5 before the next join that puts someone in 6th place
    for need,txt in ((5,'new file already has 5'),(3,'new file has 3 or 4')):
        q=[x for x in L if int(x[3][5])>=need and (need==5 or int(x[3][5])<5)]
        if q: print('    best with',txt,q[0])
