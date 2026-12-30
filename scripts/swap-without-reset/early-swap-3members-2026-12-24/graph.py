# Over-generous reachability: every exit, every warp in any event a room can run (conditions ignored), world map paths once some reachable event sets the bit.
# Leaves out chosen events. If L202 is still not reached, no exit/warp/map route avoids them. args: tag
import sys
sys.setrecursionlimit(20000)
import smrpg_events as E, smrpg_static as S
from paths import ROMS
import g
def build(t):
    R=S.Rom(ROMS[t]); b=R.b; D={}
    for i in range(4096):
        try: D[i]=E.decode_event(R,i)[2]
        except Exception: pass
    import bisect
    st=sorted((D[i][0]['off'],i) for i in D if D[i]); ks=[a for a,_ in st]
    global LINK; LINK={}
    for i,ops in D.items():
        L=set()
        if not ops: continue
        bank=ops[0]['off']&0xFF0000; last=bytes.fromhex(ops[-1]['raw'])
        if last[0] not in (0xFE,0xFF,0xD2,0xD0,0xFB): L.add(i+1)          # no return: runs on into the next event
        T=[c[0] for o in ops for c in o['cond']]+[bank|int(o['raw'][4:6]+o['raw'][2:4],16) for o in ops if o['op'] in(0xD2,0xD3)]
        for a in T:
            k=bisect.bisect_right(ks,a)-1
            if k>=0 and st[k][1]!=i and (a&0xFF0000)==bank: L.add(st[k][1])
        LINK[i]=L
    return R,b,D
def reach(R,b,D,ban,start_rooms=(),start_locs=(8,),bits=()):
    bits=set(bits); rooms=set(); locs=set(); evs=set(); par={}
    Q=[('L',l,'start') for l in start_rooms]+[('W',l,'start') for l in start_locs]
    subs={}
    def evwalk(i,frm):
        if i in evs or i in ban or i not in D: return
        evs.add(i)
        for j in LINK.get(i,()): evwalk(j,frm)
        for o in D[i]:
            r=bytes.fromhex(o['raw'])+b'\0'*6; op=r[0]
            if op in(0xD0,0xD1,0x40,0x44,0x45): evwalk((r[1]|r[2]<<8)&0xFFF,frm)
            elif op==0xFD and r[1]==0x46: evwalk((r[2]|r[3]<<8)&0xFFF,frm)
            elif op==0xFD and r[1]==0x3E: evwalk((r[3]|r[4]<<8)&0xFFF,frm)
            elif op==0x68: Q.append(('L',r[1]|(r[2]&1)<<8,'ev%d in %s'%(i,frm)))
            elif op==0x4B: Q.append(('W',r[1],'ev%d in %s'%(i,frm)))
            for a,bit,w,how,v in o['w']:
                if how=='set' and isinstance(a,int) and 0x7045<=a<=0x7085: bits.add((a,bit))
    def loc(n): 
        o=0x3EF830+16*n; w=lambda k:b[o+k]|b[o+k+1]<<8
        nb=[]
        for k in range(4):
            v=w(8+2*k)
            if v!=0xFFFF: nb.append(((((v&0x1FF)>>3)+0x7045,v&7),b[o+9+2*k]>>1))
        return bool(b[o+3]&0x40),w(4)&0xFFF,b[o+6],b[o+7],nb
    while True:
        n0=(len(rooms),len(locs),len(evs),len(bits))
        while Q:
            k,n,frm=Q.pop(0)
            if k=='L':
                if n in rooms: continue
                rooms.add(n); par[('L',n)]=frm; tag='L%d'%n
                for x in R.exits(n): Q.append(('L' if x['type']==0 else 'W',x['dest'],'exit of '+tag))
                m,en,fs=R.fields(n)
                if en is not None: evwalk(en&0xFFF,tag)
                for f in fs: evwalk(f['event'],tag)
                for gr in R.npcs(n):
                    for it in gr['instances']:
                        if 'event' in it: evwalk(it['event'],tag)
            else:
                if n in locs or n>56: continue
                locs.add(n); par[('W',n)]=frm
        for n in sorted(locs):
            go,ev,A,B,nb=loc(n)
            if go: Q+= [('W',A,'loc%d'%n),('W',B,'loc%d'%n)]
            else: evwalk(ev,'loc%d'%n)
            for bt,d in nb:
                if bt in bits and d not in locs: Q.append(('W',d,'path %04X.%d from loc%d'%(bt[0],bt[1],n)))
        if n0==(len(rooms),len(locs),len(evs),len(bits)): break
    return rooms,locs,evs,par
def chain(par,k):
    out=[]
    while k in par and len(out)<60:
        f=par[k]; out.append('%s%d <- %s'%(k[0],k[1],f)); import re
        m=re.search(r'(L|loc)(\d+)$',f)
        if not m: break
        k=('L' if m[1]=='L' else 'W',int(m[2]))
    return ' ; '.join(out)
if __name__=='__main__':
    for t in ('US','JP'):
        X=build(t)
        for name,ban in (('nothing banned',()),('no Geno join (2448)',(2448,)),('no 2448, no 2437',(2448,2437)),('no Mallow join (331)',(331,)),('no 331, no 332',(331,332))):
            r,l,ev,par=reach(*X,ban=set(ban)|{3090,1386,1390,1391},start_rooms=(16,))
            print(t,name,'| rooms',len(r),'map spots',len(l),'| L202',202 in r,'| Pipe Vault side L125',125 in r,'Moleville L102',102 in r,"Bandit's Way L76",76 in r,"Land's End L137",137 in r)
            if ban and 202 in r: print('    ',chain(par,('L',202)))
