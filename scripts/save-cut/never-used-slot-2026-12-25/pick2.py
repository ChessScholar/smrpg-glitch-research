"""given real saves made after a shop trip, find the shopping list that passes over an FF slot. usage: pick.py waitsfile presetfile buyrows(done) maxops"""
import sys,itertools
sys.path.insert(0,'../smrpg-hunt-swap/scripts')
from paths import *
r=open('jp.sfc','rb').read(); pc=lambda i:r[0x3A3BFF+2*i]|r[0x3A3C00+2*i]<<8
SHOP=[int(x,16) for x in (sys.argv[5] if len(sys.argv)>5 else '60,63,66,67,25,26,4C,54').split(',')]; S=lambda c:(c&255)+(c>>8)
b=open(sys.argv[1],'rb').read(); n=0x7FF; W={b[i]:b[i+1:i+n] for i in range(0,len(b),n)}; p=open(sys.argv[2],'rb').read()[:0x7FE]; done=[int(x,16) for x in sys.argv[3].split(',') if x]; mx=int(sys.argv[4])
y=W[0]; print('changed by the trip:',' '.join('%X:%02X>%02X'%(i,p[i],y[i]) for i in range(0x7FC) if p[i]!=y[i]))
N={}
for w,y in W.items():
    t=sum(y[:0x3D5])
    for c in range(0x3D5,0x453): N.setdefault((-(t+0xFF*(0x7FC-c))+32768)%65536-32768,[]).append((w,'%X'%c)); t+=y[c]
c0=p[0xAF]|p[0xB0]<<8; free=sum(x==0xFF for x in p[0x82:0x9F])
def eff(ops):
    coin=c0; d=0
    for o,i in ops: coin+= -pc(i) if o=='buy' else pc(i)//2; d+= (i-255) if o=='buy' else 255-i
    return coin,d+S(coin)-S(c0)
base=eff([('buy',k) for k in done])[1]; own=[i for i in p[0x64:0x9F] if i!=0xFF and i<0xA0]
ops=[('buy',i) for i in SHOP]+[('sell',i) for i in sorted(set(own+SHOP))]; res=[]
for k in range(0,mx+1):
    for c in itertools.combinations_with_replacement(ops,k):
        coin,t=eff(c); lo=c0-sum(pc(i) for o,i in c if o=='buy')
        if lo<0 or any(own.count(i)+sum(q==('buy',i) for q in c)-sum(q==('sell',i) for q in c)<0 for i in set(own+SHOP)): continue
        if any(o=='sell' and ('buy',i) in c for o,i in c) and False: continue
        if t-base in N: res.append((sum(o=='sell' for o,_ in c),k,-len(N[t-base]),['%s %02X'%q for q in c],coin,N[t-base][:6]))
res.sort(key=lambda q:(q[1]+2*(q[0]>0),q[2])); print(len(res)); [print(q[3:]) for q in res[:16]]
