import odds2; from odds2 import *
t=Tab('../tables/card12_45.pkl'); N=t.new(246); O=t.sl[0]; B=open('../cards/old_016_before_trade.bin','rb').read()[:0x7FE]
show=lambda n,s:print(n,'coins',s[0xAF]+256*s[0xB0],'party',s[0x3C2],s[0x3C3:0x3C8].hex(),'height %02X'%s[0x3D4],'cam',s[0x3D8:0x3E8].hex(),'Swap',s[0x452]>>2&1,'items',bytes(x for x in s[0x82:0xA0] if x!=255).hex(' '),'gear',bytes(x for x in s[0x64:0x82] if x!=255).hex(' '))
show('012 new',N); show('016 traded',O); show('016 before trade',B)
def fix(d): d=bytearray(d); s=(0xFFFF-sum(d[:0x7FC]))&0xFFFF; d[0x7FC]=s&255; d[0x7FD]=s>>8; return bytes(d)
def cuts(new,old):
    r=[]
    for c in range(1,0x7FC):
        x=new[:c]+old[c:]
        if ok(x) and x!=old and x!=new and x[0x452]&4 and x[0x3C2]<=3 and 2 not in x[0x3C3:0x3C3+x[0x3C2]]: r.append(c)
    return r
rg=lambda r:'%d cuts %s'%(len(r),'%X-%X'%(r[0],r[-1]) if r else '')
i=B.index(0x61,0x82); M=bytearray(B); M[i]=255; M[0x3D4]=0x45; M[0x3D8:0x3E8]=O[0x3D8:0x3E8]; M[0x40A]=O[0x40A]; M=fix(M)
P=bytearray(B); P[0x3D4]=0x45; P[0x3D8:0x3E8]=O[0x3D8:0x3E8]; P[0x40A]=O[0x40A]; P=fix(P)
print('sum difference old-new, bytes 0-3C6:',sum(M[:0x3C7])-sum(N[:0x3C7]),'(shop trade',sum(O[:0x3C7])-sum(N[:0x3C7]),', untouched',sum(P[:0x3C7])-sum(N[:0x3C7]),')')
for n,o in (('shop trade',O),('1 Mid Mushroom gone',M),('nothing done',P)):
    print(n,'| same height:',rg(cuts(N,o)),'| new save at 46:',rg(cuts(t.new(248),o)),'| at 4B:',rg(cuts(t.new(251),o)))
odds2.word=lambda old,new,c,S2:'early' if c<=0 else (lambda x:'early' if x==old else 'empty' if not ok(x) else 'late' if x==S2 or not x[0x452]&4 else 'HIT' if x[0x3C2]<=3 and 2 not in x[0x3C3:0x3C3+x[0x3C2]] else 'other')(new[:c]+old[c:])
for n,o in (('shop trade',O),('1 Mid Mushroom gone',M)):
    t.sl[0]=o; CACHE.clear()
    for g in (5,10): print(n,'spread',g,'ms:',' '.join('%s 1 in %.0f'%('single press +-%g frames'%s if s else 'B mashed',1/max(odds(t,g,s,(0,))['HIT'],1e-9)) for s in (1,1.5,2,3,4,0)))
t2=Tab('../tables/card_ON_b.pkl'); CACHE.clear()
for g in (5,10): print('015 alone spread',g,'ms:',' '.join('%s 1 in %.0f'%('single press +-%g frames'%s if s else 'B mashed',1/odds(t2,g,s)['HIT']) for s in (1,1.5,2,3,4,0)))
