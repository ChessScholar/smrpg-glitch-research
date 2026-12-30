"""read_save.py : reads copied save files (.srm). It never writes to them.
  python read_save.py START.srm              checks the prepared card (height, camera, stopping points)
  python read_save.py START.srm TRY.srm ..   says for slots 1, 3 and 4 what each Reset left, and the shop trade for a near miss
START.srm = the prepared card from before the tries: slot 2 = new save (no Bowser), slots 1, 3, 4 = old saves (after Bowser joined)."""
import sys,itertools
sys.stdout.reconfigure(encoding='utf-8')
NAME={8:'パンチグローブ (Punch Glove)',9:'フィンガーショット (Finger Shot)',0xA:'シンバル (Cymbals)',0x25:'ふつうのつなぎ (Shirt)',0x2A:'ばっちりパンツ (Mega Pants)',0x2B:'ばっちいパンツ (Work Pants)',0x2C:'ばっちりマント (Mega Cape)',0x61:'スーパーキノコ (Mid Mushroom)',0x63:'ハニーシロップ (Honey Syrup)',0x64:'メイプルシロップ (Maple Syrup)',0x66:'ふっかつドリンク (Pick Me Up)',0x67:'リフレッシュジュース (Able Juice)',0x69:'ツヨクナール (Energizer)',0x6F:'ねむりだま (Sleepy Bomb)'}
PRICE={8:36,9:50,0xA:42,0x25:7,0x2A:22,0x2B:22,0x2C:22,0x61:20,0x63:10,0x64:30,0x66:5,0x67:4,0x69:2}; SHOP=[8,9,0xA,0x2C,0x2A,0x2B,0x61,0x64]
EASY={1:[('buy',8),('buy',8),('sell',0x66),('sell',0x66)],2:[('buy',8),('buy',8),('sell',0x66),('sell',0x67)],4:[('buy',0xA),('buy',0xA),('sell',0x63),('sell',0x67)],6:[('buy',8),('buy',8),('sell',0x67),('sell',0x69)],9:[('buy',8),('buy',9),('sell',0x63),('sell',0x67)],12:[('buy',0x2A),('sell',0x2B)],-192:[('buy',0x64),('sell',0x2B),('sell',0x67)]}
def slots(f):
    d=open(f,'rb').read(); assert len(d)>=0x2000,f+' is too short for a save file'; return [d[i*0x800:i*0x800+0x7FE] for i in range(4)]
total=lambda b:(sum(b[:0x7FC])+b[0x7FC]+256*b[0x7FD])&0xFFFF
coins=lambda b:b[0xAF]+256*b[0xB0]
def play(N,ops):
    """the new save's front total change and the coins after each step, or None if a step can't be done"""
    c=coins(N); own=[x for x in N[0x64:0xA0] if x!=255]; ch=0; L=[]
    for o,i in ops:
        if o=='buy': c-=PRICE[i]; own.append(i); ch+=i-255
        else:
            if i not in own: return None
            own.remove(i); c+=PRICE[i]//2; ch+=255-i
        if c<0: return None
        L.append(c)
    return ch+(c&255)+(c>>8)-N[0xAF]-N[0xB0],L
def trade(N,D):
    """steps that lower the new save's total by D"""
    q=EASY.get(D); r=q and play(N,q)
    if r and r[0]==-D: return q,r[1]
    own=sorted({x for x in N[0x64:0xA0] if x in PRICE}); ops=[('buy',i) for i in SHOP]+[('sell',i) for i in own]
    for k in range(1,5):
        for q in itertools.combinations_with_replacement(ops,k):
            if any(('buy',i) in q for o,i in q if o=='sell'): continue
            r=play(N,q)
            if r and r[0]==-D: return q,r[1]
    return None
def look(x,N,O):
    if x==O: return 'early',0
    if total(x)==0xFFFF: return ('HIT',0) if x[0x3C2]==N[0x3C2] and x[0x452]&4 else ('late',0) if x[0x3C2]==N[0x3C2] else ('other save',0)
    D=(total(N[:1]+x[1:])-0xFFFF+0x8000)%0x10000-0x8000
    n=N[0x3C2]      # party size and the members that count; a 4th place left over from the old save is not used by the game
    if x[0x3C2]==n and x[0x3C3:0x3C3+n]==N[0x3C3:0x3C3+n] and x[0x452]&4 and x[1:0x3C0]==N[1:0x3C0] and D: return 'NEAR',D
    return 'empty, no use',0
if __name__=='__main__':
    if len(sys.argv)<2: print(__doc__); sys.exit()
    R=slots(sys.argv[1]); N=R[1]; print('Prepared card:')
    for i,x in enumerate(R):
        if total(x)!=0xFFFF: print('  slot',i+1,'does not load'); continue
        n=0 if i==1 else sum(sum(N[:c])==sum(x[:c]) for c in range(0x3C7,0x452)); print('  slot %d: %d coins, %d members, Swap %s, height %02X, camera %s%s'%(i+1,coins(x),x[0x3C2],'on' if x[0x452]&4 else 'off',x[0x3D4],x[0x3D8:0x3DA].hex()+'/'+x[0x3E0:0x3E2].hex(),'' if i==1 else ', stopping points %d%s'%(n,' (good)' if n==125 else ' (make this save again)')))
    for f in sys.argv[2:]:
        print(f)
        for i,x in enumerate(slots(f)):
            if i==1: continue
            w,D=look(x,N,R[i]); print('  slot %d: %s'%(i+1,{'early':'too early, nothing changed','late':'too late, whole new save','HIT':'HIT. Load it and press X','NEAR':'NEAR MISS, total off by %d. Keep this file!'%D}.get(w,w)))
            if w=='NEAR':
                t=trade(N,D)
                if not t: print('     no trade with 4 steps or fewer, go on trying'); continue
                print('     Load slot 2 (%d coins), Moleville item shop:'%coins(N))
                for (o,k),c in zip(*t): print('       %s 1 %s -> %d coins'%(o,NAME.get(k,'%02X'%k),c))
                print('     Save on slot 2, then do the second Reset over slot %d.'%(i+1))
