# Rebuild the best Swap pairs byte by byte: do the trade, use the same walk, then test every stopping point with the game's own total
from lib import *
from trades import say,I
S={s.key:s for s in load()}
def trade(d,steps,shift=0):
    d=bytearray(d); c=d[0xAF]|d[0xB0]<<8
    for k,it,n in steps:
        a,z=(0x64,0x82) if I[it][3]=='g' else (0x82,0xA0); p=I[it][2]
        for _ in range(n):
            if k=='buy': i=d.index(255,a,z); d[i]=it; c-=p
            else: i=d.index(it,a,z); d[i]=255; c+=p//2 if k=='sell' else 0
    c+=shift; assert 0<=c<=999; d[0xAF],d[0xB0]=c&255,c>>8; return d,c
def fix(d): t=(sum(d[:0x7FC])&0xFFFF)^0xFFFF; d[0x7FC],d[0x7FD]=t&255,t>>8; return d
T=[('012',[('buy',102,1)],'016',[]),('012',[],'016',[('throw away',97,1)]),('015',[],'15b',[('coins',0,0)]),('014',[('buy',39,1),('buy',10,1)],'15b',[]),('013',[('buy',102,1),('buy',76,1)],'15b',[]),('015',[('buy',8,1)],'016',[('buy',96,1)]),('013',[('buy',99,1),('buy',97,1)],'16t',[]),('014',[('buy',96,1),('buy',43,1)],'016',[]),('15a',[],'15b',[]),('010',[('buy',78,1)]*0,'016',[])]
if __name__=='__main__':
    for a,t,b,u in T:
        n,cn=trade(S[a].d,t); o,co=trade(S[b].d,[x for x in u if x[0]!='coins'],-15 if u and u[0][0]=='coins' else 0)
        for h in(0,1):                               # h: height of the new save is 1 above the old one
            m=bytearray(n)
            for i in WALK: m[i]=o[i]
            m[0x3D4]=(o[0x3D4]+h)&255; m=fix(m); O=fix(bytearray(o)); hit=[c for c in range(1,0x7FC) if ok(m[:c]+O[c:])]
            sw=[c for c in hit if 0x3C3<=c<=0x452 and (m[:c]+O[c:])[0x452]>>2&1 and 2 not in (m[:c]+O[c:])[0x3C3:0x3C3+(m[:c]+O[c:])[0x3C2]]]
            print(a,cn,'over',b,co,'height+%d'%h,'Swap points',len(sw),('%X-%X'%(sw[0],sw[-1]) if sw else ''),'all fitting',len(hit),'| lv',m[0],'stars new/old',m[0x4C5],O[0x4C5],ptxt(party(m)),'| buy' ,[(I[x[1]][1],I[x[1]][0]) for x in t+u if x[1] in I])
