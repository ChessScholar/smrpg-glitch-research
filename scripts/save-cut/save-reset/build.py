# Builds half-written test files from COPIES. Never point OUT at an emulator's save folder.
import sys,os
from lib import slots
def ck(d): return (sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8)
def seal(d): c=(sum(d[:0x7FC])&0xFFFF)^0xFFFF; d[0x7FC]=c&255; d[0x7FD]=c>>8; return d
def mix(new,old,k): return bytes(new[:k])+bytes(old[k:])
def show(t,m): print('  %-34s check %s size %d members %s swap %d room %d lv %s coins %d'%(t,'PASS' if ck(m) else 'fail',m[0x3C2],list(m[0x3C3:0x3C8]),m[0x452]>>2&1,m[0x3C0]|m[0x3C1]<<8,'/'.join(str(m[20*i]) for i in range(5)),m[0xAF]|m[0xB0]<<8))
def put(name,m):
    os.makedirs('mixed',exist_ok=True); b=bytearray(b'\xff'*0x2000); b[0:0x800]=m; open('mixed/'+name,'wb').write(b)
JP=[d for f,s,d in slots('saves/jp19') if s==0]
US=[d for f,s,d in sorted(slots('saves/us'))]
# The US presets carry a different file name in each slot (B5-BC). One real run has one name, so give them all the same one.
US=[bytes(seal(bytearray(d[:0xB5]+US[0][0xB5:0xBD]+d[0xBD:]))) for d in US]
if __name__=='__main__':
  for v,S in(('JP',JP),('US',US)):
    print(v,len(S),'files; bytes D0-3BF same in all:',len({d[0xD0:0x3C0] for d in S})==1)
    A=mix(S[8],S[44],0x41B); show('A 008 over 044, cut 41B, no edit',A); put('A_%s_party2_swap_cut41B.srm'%v,A)
    from run_pairs import runs
    n0,a0,b0,D0=max(runs(S[15],S[16])); print('  015 over 016: widest run %d cuts %X-%X new-old %d'%(n0,a0,b0,D0))
    n=bytearray(S[15]); t=[c for c in range(1000) if (c&255)+(c>>8)==n[0xAF]+n[0xB0]-D0]; print('  coin counts that fix it:',t)
    if not t: continue
    c=t[-1]; n[0xAF]=c&255; n[0xB0]=c>>8; seal(n)
    ok=[k for k in range(0x7FE) if ck(mix(n,S[16],k)) and n[0x3C2]!=S[16][0x3C2] and k>0x3C2 and k<=0x452]
    print('  B passing cuts %X-%X count %d contiguous %s'%(ok[0],ok[-1],len(ok),ok[-1]-ok[0]+1==len(ok)))
    B=mix(n,S[16],0x427); show('B 015 (coins edited) over 016, cut 427',B); put('B_%s_party3_swap_cut427.srm'%v,B)
    P=lambda d:sum(d[:0xD0])
    print('  consecutive saves, change in 0-CF sum:',[(i,P(S[i])-P(S[i-1])) for i in range(1,55)][:30])
    i,j=47,46; C=mix(S[i],S[j],0x240); okc=[k for k in range(0x7FE) if ck(mix(S[i],S[j],k)) and 0xCF<=k<=0x3C0]
    show('C 047 over 046, cut 240, no edit',C); print('  C passing cuts %X-%X count %d'%(okc[0],okc[-1],len(okc)))
    r=sorted((abs(P(S[i])-P(S[j])),P(S[i])-P(S[j]),i,j) for i in range(55) for j in range(i))
    print('  C later items over earlier story: exact pairs',[(i,j) for a,D,i,j in r if a==0],'closest',[(D,i,j) for a,D,i,j in r if a][:8],'within 255:',sum(a<=255 for a,*_ in r),'of',len(r))
