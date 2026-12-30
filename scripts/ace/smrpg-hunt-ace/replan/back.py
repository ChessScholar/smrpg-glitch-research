import pickle,time,itertools
ops,src=pickle.load(open('../out/mv.pkl','rb')); T=time.time()
start={230:'7Ffeffffff',232:'FDff81feff',233:'0000000000',234:'000000de00',235:'0000000000',236:'CF20030080',237:'00c0ff0000',238:'0000000000'}
ops={S:{(int(a),int(b)):[(int(r),int(c),int(v)) for r,c,v in w] for (a,b),w in o.items()} for S,o in ops.items()}
le=lambda h:int.from_bytes(bytes.fromhex(h),'little')
def spec(**k):  # field -> (mask,value)
    m=v=0
    for i,n in enumerate(('id','op','lo','hi','bk')):
        if n in k:
            x=k[n]; x=x if isinstance(x,tuple) else (0xFF,x); m|=x[0]<<8*i; v|=x[1]<<8*i
    return m,v
G={'4C lo 7E':spec(id=0x66,op=0x4C,hi=0x7E),'JML [7Exx]':spec(id=0x66,op=0xDC,lo=(1,0),hi=0x7E),'JMP (7Exx)':spec(id=0x66,op=0x6C,lo=(1,0),hi=0x7E),'JSR':spec(id=0x66,op=0x20,hi=0x7E),
 'JML 40:3E':spec(id=0x66,op=0x5C,hi=0x3E,bk=(0xF8,0x40)),'JML 40:BE':spec(id=0x66,op=0x5C,hi=0xBE,bk=(0xF8,0x40)),'JSL 40:3E':spec(id=0x66,op=0x22,hi=0x3E,bk=(0xF8,0x40)),'BRL':spec(id=0x66,op=0x82,hi=0x7E,lo=(0x80,0)),'JMP 4218':spec(id=0x66,op=0x4C,lo=0x18,hi=0x42),'JMP 421A':spec(id=0x66,op=0x4C,lo=0x1A,hi=0x42)}
for n,o in (('EA',0xEA),('18',0x18),('38',0x38),('1A',0x1A),('0A',0x0A),('8A',0x8A),('98',0x98),('08',8),('48',0x48),('E8',0xE8),('C8',0xC8),('CA',0xCA),('88',0x88),('AA',0xAA),('A8',0xA8),('0B',0xB),('8B',0x8B),('4A',0x4A),('B8',0xB8)):
    G['%s 4C lo 7E'%n]=spec(id=0x66,op=o,lo=0x4C,bk=0x7E); G['%s 20 lo 7E'%n]=spec(id=0x66,op=o,lo=0x20,bk=0x7E)
if __name__=='__main__':
    for S in start:
        s0=le(start[S]); mv=list(ops[S]); best=[]
        for nm,(M,V) in G.items():
            fr=[(M,())]; seen={M}; ok=None
            for d in range(0,9):
                for m,p in fr:
                    if (s0^V)&m==0: ok=(d,p); break
                if ok: break
                nx=[]
                for m,p in fr:
                    bad=(s0^V)&m
                    for i,(a,b) in enumerate(mv):
                        if (a&m&~V) or (b&m&V): continue
                        if not ((a|b)&bad): continue
                        m2=m&~(a|b)
                        if m2 not in seen: seen.add(m2); nx.append((m2,p+(i,)))
                nx.sort(key=lambda t:bin((s0^V)&t[0]).count('1')); fr=nx[:3000]
                if not fr: break
            left=min((bin((s0^V)&m).count('1') for m in seen),default=None)
            best.append((ok[0] if ok else 99,left,nm,ok))
        best.sort(key=lambda t:(t[0],t[1])); print(S,start[S],[(b[0],b[1],b[2]) for b in best[:6]],round(time.time()-T,1),flush=True)
        if best[0][3]:
            d,p=best[0][3]; s=s0
            for i in reversed(p):
                a,b=mv[i]; s=(s|a)&~b; w=ops[S][mv[i]]; print('    ',s.to_bytes(5,'little').hex(),[('%03X'%src[r][0],'spot',src[r][1],'into',171+c,'event',ev) for r,c,ev in w[:3]],len(w))
