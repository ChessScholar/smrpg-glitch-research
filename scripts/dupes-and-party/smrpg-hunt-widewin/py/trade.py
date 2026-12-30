import struct,json,itertools,sys,os
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
jp=open(os.path.join(R_,'jp.sfc'),'rb').read(); nm=json.load(open(os.path.join(R_,'..','smrpg-anycart-tas','play','items.json')))
price=[struct.unpack_from('<H',jp,0x3A40F2-0x4F3+2*i)[0] for i in range(256)]
f=lambda c:(c&255)+(c>>8)
def find(need,coins,sell,buy,maxn=5):
    """actions that change the byte sum by exactly need. sell: {id:count}, buy: ids"""
    A=[('sell',i) for i in sell]+[('buy',i) for i in buy]; out=[]
    for n in range(1,maxn+1):
        for cb in itertools.combinations_with_replacement(A,n):
            if any(cb.count(('sell',i))>k for i,k in sell.items()): continue
            c=coins+sum(price[i]//2 for a,i in cb if a=='sell'); d=sum(255-i for a,i in cb if a=='sell')-sum(255-i for a,i in cb if a=='buy')
            c2=c-sum(price[i] for a,i in cb if a=='buy')
            if c2<0 or c>999: continue
            if (d+f(c2)-f(coins)-need)%65536==0: out.append((n,cb,c2))
        if len(out)>12: break
    return out
if __name__=='__main__':
    S={0x6f:1,0x70:1,0x71:5,0x72:7,0x83:1,0x66:3,0x14:1}; Bu=[0x17,0x36,0x61,0x64,0x66,0x67,0x7f]
    for n,cb,c in find(360,115,S,Bu,4)[:25]: print(n,[(a,nm[i][1:]) for a,i in cb],'coins',c)
