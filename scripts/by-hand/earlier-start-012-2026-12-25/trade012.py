"""Which Moleville shop trade makes ChessScholar's after-Bowser save fit preset 012 (JP 1.0)?
python trade012.py --coins 823 --items "61 63 66 66 66 67 67 67 69 6B 6F 75 75 81 83" --gear "05 07 25 2B" --key "A0" --cart 1BB1 [--mario S --geno HP --mallow POW] [--frog 14] [--maxfp 15] [--c8 3F]
Ids are hex. Everything not given is taken from preset 016. HP and FP must be full in the save. --cart = mine cart record in frames, hex.
Prints trades for the real try, and for the wide sum check (LV 4, 3 stars, Bowser still in the party)."""
import argparse,itertools,os
H=os.path.dirname(os.path.abspath(__file__)); N=open(H+'/new_012.bin','rb').read(); O=bytearray(open(H+'/old_016_before_trade.bin','rb').read())
P={5:70,7:20,8:36,9:50,0xA:42,0x25:7,0x29:22,0x2A:22,0x2B:22,0x2C:22,0x61:20,0x63:10,0x64:30,0x66:5,0x67:4,0x69:2,0x6B:400,0x6F:1,0x81:246,0x83:400}
NAME={5:'Hammer',7:'NokNok Shell',8:'Punch Glove',9:'Finger Shot',0xA:'Cymbals',0x25:'Shirt',0x29:'Mega Shirt',0x2A:'Mega Pants',0x2B:'Work Pants',0x2C:'Mega Cape',0x61:'Mid Mushroom',0x63:'Honey Syrup',0x64:'Maple Syrup',0x66:'Pick Me Up',0x67:'Able Juice',0x69:'Energizer',0x6B:'Red Essence',0x6F:'Sleepy Bomb',0x81:'Wallet',0x83:'Rock Candy'}
SHOP=[8,9,0xA,0x29,0x2C,0x2A,0x2B,0x61,0x64]; KEEP={5,7,0x6B,0x81,0x83}
a=argparse.ArgumentParser(); [a.add_argument('--'+x) for x in('coins','items','gear','key','cart','mario','geno','mallow','frog','maxfp','c8')]; a=a.parse_args()
hx=lambda s:[int(x,16) for x in s.split()]
def put(at,n,s): v=hx(s); O[at:at+n]=bytes(v+[255]*(n-len(v)))
if a.items is not None: put(0x82,30,a.items)
if a.gear is not None: put(0x64,30,a.gear)
if a.key is not None: put(0xA0,15,a.key)
if a.coins: c=int(a.coins); O[0xAF],O[0xB0]=c&255,c>>8
if a.cart: c=int(a.cart,16); O[0xCC],O[0xCD]=c&255,c>>8
if a.frog: O[0xB3]=int(a.frog)
if a.maxfp: O[0xB1]=O[0xB2]=int(a.maxfp)
if a.c8: O[0xC8]=int(a.c8,16)
# level-up bonuses. preset 016 has Mario S, Geno HP, Mallow POW
B={'mario':(0,(3,1,1,3,1),'S'),'geno':(3,(6,1,1,1,1),'HP'),'mallow':(4,(4,1,1,2,1),'POW')}
for who,(k,(hp,at,de,ma,md),was) in B.items():
    now=(getattr(a,who) or was).upper()
    for t,s in((was,-1),(now,1)):
        if t=='HP': O[20*k+1]+=s*hp; O[20*k+3]+=s*hp
        elif t=='POW': O[20*k+6]+=s*at; O[20*k+7]+=s*de
        else: O[20*k+8]+=s*ma; O[20*k+9]+=s*md
S=lambda c:(c&255)+(c>>8); c0=O[0xAF]|O[0xB0]<<8; own=[x for x in O[0x64:0xA0] if x!=255]
def solve(need):
    ops=[('buy',i,-P[i],i-255) for i in SHOP]+[('sell',i,P[i]//2,255-i) for i in sorted(set(own)) if i in P and i not in KEEP]; out=[]
    for k in range(0,6):
        for q in itertools.combinations_with_replacement(ops,k):
            if any(q.count(x)>own.count(x[1]) for x in q if x[0]=='sell') or any(x[0]!=y[0] and x[1]==y[1] for x in q for y in q): continue
            c=c0+sum(x[2] for x in q)
            if 0<=c<=999 and c0+sum(x[2] for x in q if x[0]=='buy')>=0 and sum(x[3] for x in q)+S(c)-S(c0)==need: out.append((q,c))
        if len(out)>=3: break
    return out
real=sum(N[:0x3D4])-sum(O[:0x3D4]); wide=sum(N[:0x3C0])-sum(O[:0x3C0])
for tag,need in(('REAL TRY',real),('SUM CHECK',wide)):
    print(tag,'needs',need)
    for q,c in solve(need)[:4]: print('   ',', '.join('%s %s (%02X)'%(o,NAME[i],i) for o,i,_,_ in q) or 'no trade','-> end with',c,'coins')
