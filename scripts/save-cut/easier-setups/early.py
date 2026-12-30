# early pairs with no post-Bowser file: what differs in each part of the file, and how far the sum is off
exec(open('pairs2.py').read().split("print('3E0-3E7")[0])
U=[(n[:3],d) for n,d in F if not d[0x452]>>2&1]
room=lambda d:d[0x3C0]|d[0x3C1]<<8
same=[(a,b) for i,(a,x) in enumerate(U) for b,y in U[i+1:] if room(x)==room(y)]
print('early saves',len(U),'same-room pairs',same)
S=dict(U)
def longest(o,n,lo,hi): # longest stretch of equal bytes = widest possible window between lo and hi
    best=(0,0,0); s=lo
    for i in range(lo,hi+1):
        if i==hi or o[i]!=n[i]:
            if i-s+1>best[0]: best=(i-s+1,s,i)
            s=i+1
    return best
for a,b in same:
    o,n=S[a],S[b]
    parts={'items cut CF-3C0':sum(n[:0xCF])-sum(o[:0xCF])}
    z=longest(o,n,0x4F0,0x7FC); w=longest(o,n,0x3C8,0x4F0)
    print(a,b,'sum off at items cut',parts['items cut CF-3C0'],'| widest after flags %d cuts %X-%X'%z,'sum off',sum(n[:z[1]])-sum(o[:z[1]]),'| widest inside flags %d %X-%X'%w,'sum off',sum(n[:w[1]])-sum(o[:w[1]]))
us=52*1364/1324/21.477272
for n in (11,57,125,139,460,754): print(n,'cuts = %.0f us, 1 in %d if the frame is right'%(n*us,round(16639/(n*us))))
