"""sumr.py PREFIX : whole rounds: how many reached the end, tries per round"""
import glob,re,sys
for p in sys.argv[1:]:
    A=[];open_=0;no=0;S=[];F=[];d=0;near=0;hitdirect=0
    for f in sorted(glob.glob('../log/%s_*.txt'%p)):
        t=open(f).read(); m=re.search(r'tries (\d+) 2nd tries (\d+) all (\d+).*card copies (\d+) near misses worked on (\d+) emulator frames in tries (\d+)',t)
        if not m: open_+=1; continue
        if 'no hit' in t: no+=1
        x=list(map(int,m.groups())); A.append(x); d+='DONE' in t and t.count('party size 3, members [0, 4, 3], Swap flag 1')==2
        hitdirect+= x[1]==0 and 'HIT in slot' in t
    n=len(A)
    if not n: print(p,'nothing finished, running',open_); continue
    T=sorted(a[2] for a in A); h=n-no
    print('%s: finished %d, Swap opened + saved + loaded again %d, gave up %d, still running %d | tries in all %d, hits %d = 1 in %.0f | middle round %d, fastest %d, slowest %d | first tries %d, second tries %d, direct hits %d, near misses worked on %d, card copies %d, frames per try %.0f'%(p,n,d,no,open_,sum(T),h,sum(T)/max(h,1),T[n//2],T[0],T[-1],sum(a[0] for a in A),sum(a[1] for a in A),hitdirect,sum(a[4] for a in A),sum(a[3] for a in A),sum(a[5] for a in A)/sum(T)))
