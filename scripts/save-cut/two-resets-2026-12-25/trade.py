# shop trades for save 015 in Moleville (shop list, prices from the JP ROM). eff = change of the byte sum
import itertools,sys
r=open('C:/SMRPG/smrpg-hunt-flowercheck/jp.sfc','rb').read(); pc=lambda i:r[0x3A3BFF+2*i]|r[0x3A3C00+2*i]<<8
cs=lambda c:(c&255)+(c>>8)
def table(s,buy,mx,inn=10,keep=()):
    own={}
    for i in list(s[0x64:0x82])+list(s[0x82:0x9F]):
        if i!=0xFF: own[i]=own.get(i,0)+1
    free=sum(i==0xFF for i in s[0x82:0x9F]); start=s[0xAF]|s[0xB0]<<8; T={}
    ops=[('buy',i) for i in buy]+[('sell',i) for i in sorted(set(own)-set(keep)) if pc(i)>1]+([('inn',0)] if inn else [])
    for n in range(0,mx+1):
        for c in itertools.combinations_with_replacement(ops,n):
            coin=start; d=0; cnt=dict(own); ok=True
            for o,i in c:
                if o=='buy': cnt[i]=cnt.get(i,0)+1; coin-=pc(i); d+=i-255
                elif o=='inn': coin-=inn
            if coin<0: continue
            for o,i in c:
                if o=='sell': cnt[i]=cnt.get(i,0)-1; ok&=cnt[i]>=0; coin+=pc(i)//2; d+=255-i
            if ok and coin<=999 and not any(('buy',i) in c for o,i in c if o=='sell'): T.setdefault(d+cs(coin)-cs(start),(n,c,coin))
    return T
