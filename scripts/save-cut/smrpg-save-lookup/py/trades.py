# Cheapest things a player can do to move a save's total. plans(save) -> {change of the total: (cost, steps, coins after)}
from lib import *
I={int(k):v for k,v in G['items'].items()}; bs=lambda c:(c&255)+(c>>8)
SHOPS={int(k):v for k,v in G['shops'].items()}
# shop -> first step where an ordinary run can use it (guess from the route order of the presets; None at the end = no upper limit)
OPEN={0:(1,None),1:(9,None),2:(9,None),4:(11,None),5:(17,None),7:(25,None),8:(22,27),13:(28,None),14:(28,None),15:(28,None),16:(28,None),17:(30,None),18:(39,None),19:(39,None),21:(34,None),22:(43,None),23:(43,None)}
def open_shops(step): return [k for k,(a,b) in OPEN.items() if step>=a and (b is None or step<b)]
def bag(d,a,n): return [x for x in d[a:a+n] if x!=255]
def actions(d,shops):
    own={}
    for x in bag(d,0x64,30)+bag(d,0x82,30):
        if x in I and x!=0xA0: own[x]=own.get(x,0)+1
    fg=30-len(bag(d,0x64,30)); fi=30-len(bag(d,0x82,30)); sells=bool(shops); inshop={}
    for s in shops:
        for i in SHOPS[s][1]: inshop.setdefault(i,s)
    A=[]                                   # (kind,item,count,sum change without coins,coin change,cost)
    for i in inshop:
        p=I[i][2]; g=I[i][3]=='g'
        for n in range(1,min(6,(fg if g else fi)+1)): A.append(('buy',i,n,(i-255)*n,-p*n,1+.25*(n-1)))
        if (fg if g else fi)>0: A.append(('buy and sell back',i,1,0,(p>>1)-p,1.8))
    for i,k in own.items():
        p=I[i][2]; rare=0 if i in inshop else 1.5
        for n in range(1,min(k,6)+1):
            if sells and 0<p<9999: A.append(('sell',i,n,(255-i)*n,(p>>1)*n,1+.25*(n-1)+rare))
            if I[i][3]=='i': A.append(('throw away',i,n,(255-i)*n,0,1.1+.35*(n-1)+rare))
    return A
def plans(d,shops,depth=3,coins=True):
    c0=d[0xAF]|d[0xB0]<<8; A=actions(d,shops); out={0:(0,(),c0)}; A.sort(key=lambda a:a[5]); n=len(A)
    if n>140: A=A[:140]; n=140
    def put(ds,dc,cost,st):
        c=c0+dc
        if c<0 or c>999: return
        v=ds+bs(c)-bs(c0); q=out.get(v)
        if q is None or cost<q[0]: out[v]=(cost,st,c)
    for a in range(n):
        x=A[a]; put(x[3],x[4],x[5],(x,))
        for b in range(a+1,n):
            y=A[b]
            if y[1]==x[1]: continue
            s2,m2,k2=x[3]+y[3],x[4]+y[4],x[5]+y[5]+.5; put(s2,m2,k2,(x,y))
            if depth>2:
                for z in A[b+1:]:
                    if z[1]!=x[1] and z[1]!=y[1]: 
                        c=c0+m2+z[4]
                        if 0<=c<=999:
                            v=s2+z[3]+bs(c)-bs(c0); k=k2+z[5]+.5; q=out.get(v)
                            if q is None or k<q[0]: out[v]=(k,(x,y,z),c)
    return out
def order(st): return sorted(st,key=lambda a:('throw away','sell','buy and sell back','buy').index(a[0]))
def possible(d,st):
    """can the steps be done in some simple order without running out of coins or bag places?"""
    c0=d[0xAF]|d[0xB0]<<8
    for o in (('throw away','sell','buy and sell back','buy'),('buy','buy and sell back','sell','throw away')):
        c=c0; g=30-len(bag(d,0x64,30)); i=30-len(bag(d,0x82,30)); good=True
        for k,it,n,ds,dc,_ in sorted(st,key=lambda a:o.index(a[0])):
            G_=I[it][3]=='g'; 
            if k=='buy and sell back': good&=c>=I[it][2] and (g if G_ else i)>0
            c+=dc; u=-n if k=='buy' else n if k!='buy and sell back' else 0
            if G_: g+=u
            else: i+=u
            good&=0<=c<=999 and g>=0 and i>=0
        if good: return True
    return False
def say(st,c): return ', '.join('%s %s%s (%s, id %02X)'%(k,'%d '%n if n>1 else '',I[i][1],I[i][0],i) for k,i,n,_,_,_ in order(st))+(' -> %d coins'%c if st else '')
def solve(N,O,off,pn,po,top=3):
    """off = new front minus old front. Finds the cheapest mix of steps in the new save (vn) and the old save (vo): off+vn-vo = 0"""
    best=[]
    for vn,(k,st,c) in pn.items():
        q=po.get(off+vn)
        if q: best.append((k+q[0]+(1 if st and q[1] else 0),vn,off+vn))
    best.sort(); out=[]
    for k,a,b in best:
        if possible(N.d,pn[a][1]) and possible(O.d,po[b][1]): out.append((round(k,1),pn[a],po[b]))
        if len(out)>=top: break
    return out
