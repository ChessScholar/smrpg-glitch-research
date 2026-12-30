# Flag-aware reachability, written from scratch (not graph.py). A branch that needs a story bit to be SET is only followed when some reached script can set that bit.
# Everything else is generous: objects always there, both sides of every other test, Mario can walk to every exit, trigger and object of a room.
# usage: assume_reach.py  -> prints for each set of banned scenes what is reached
from assume_lib import *
import collections
b=rom; o0=0x3EF830; W=lambda o:b[o]|b[o+1]<<8
AD={}
for i,ops in D.items():
    for k,o in enumerate(ops): AD.setdefault(o['off'],(i,k))
ACT={}
for a in range(1024):
    try: ACT[a]=E.decode_action(R,a)[2]
    except Exception: pass
actbits=set()
for a,ops in ACT.items():
    for o in ops:
        for x,bit,w,how,v in o['w']:
            if isinstance(x,int) and how=='set' and bit is not None and x>=0x7045: actbits.add((x,bit,a))
LOC=[]
for n in range(56):
    o=o0+16*n; L=[]
    for k in range(4):
        v=W(o+8+2*k)
        if v!=0xFFFF: L.append(((((v&0x1FF)>>3)+0x7045,v&7),b[o+9+2*k]>>1))
    LOC.append((bool(b[o+3]&0x40),W(o+4)&0xFFF,b[o+6],b[o+7],L))
TEMP=lambda a:a<0x7045      # cleared at every room change or fight result, treated as free
def reach(ban=(),noedge=(),rooms0=(16,),locs0=(8,),bits0=(),banops=()):
    bits=set(bits0); rooms={}; locs={}; ops_=set(); par={}; pend=collections.defaultdict(set); Q=[]
    def ev(i,frm):
        if i in ban: return
        if i in D and D[i] and (i,0) not in ops_: Q.append((i,0,frm))
    def room(n,frm):
        if n in rooms or n>=512: return
        rooms[n]=frm; t='L%d'%n
        for x in R.exits(n): (room(x['dest'],'exit '+t) if x['type']==0 else loc(x['dest'],'exit '+t))
        m,en,fs=R.fields(n)
        if en is not None: ev(en&0xFFF,t)
        for f in fs: ev(f['event'],t)
        for gr in R.npcs(n):
            for it in gr['instances']:
                if 'event' in it: ev(it['event'],t)
    def loc(n,frm):
        if n in locs or n>=56: return
        locs[n]=frm; go,e,A,B,L=LOC[n]
        if go: loc(A,'stop%d'%n); loc(B,'stop%d'%n)
        else: ev(e,'stop%d'%n)
        for bt,d in L:
            if bt in bits: loc(d,'path from stop%d'%n)
            else: pend[bt].add(('loc',d,'path from stop%d'%n))
    def setbit(bt):
        if bt in bits: return
        bits.add(bt)
        for x in pend.pop(bt,()):
            if x[0]=='loc': loc(x[1],x[2])
            else: Q.append(x[1:])
    for n in rooms0: room(n,'start')
    for n in locs0: loc(n,'start')
    while Q:
        i,k,frm=Q.pop()
        if i in ban or i not in D or k>=len(D[i]) or (i,k) in ops_ or (i,k) in banops: 
            if i in D and k>=len(D[i]) and D[i] and i+1<4096: 
                t=AD.get(D[i][-1]['off']+D[i][-1]['n']); 
                if t and t not in ops_ and t[0] not in ban: Q.append((t[0],t[1],frm))
            continue
        ops_.add((i,k)); o=D[i][k]; r=bytes.fromhex(o['raw'])+b'\0'*6; op=r[0]; tag='ev%d.%d < %s'%(i,k,frm.split(' < ')[-1])
        par.setdefault(i,frm)
        for a,bit,w,how,v in o['w']:
            if how=='set' and bit is not None and isinstance(a,int): setbit((a,bit))
        n=o['n']
        if op==0x68:
            t=r[1]|(r[2]&1)<<8
            if (i,t) not in noedge: room(t,tag)
        elif op==0x4B: loc(r[1],tag)
        elif op in (0x40,0x44,0x45): ev((r[1]|r[2]<<8)&0xFFF,frm)
        elif op==0xD1: ev((r[1]|r[2]<<8)&0xFFF,frm)
        elif op==0xFD and r[1]==0x46: ev((r[2]|r[3]<<8)&0xFFF,frm)
        elif op==0xFD and r[1]==0x3E: ev((r[3]|r[4]<<8)&0xFFF,frm)
        if op==0xD0: ev((r[1]|r[2]<<8)&0xFFF,frm); continue
        if op in (0xFE,0xFF,0xFB,0xFC): continue
        if op in (0xD2,0xD3):
            t=AD.get((o['off']&0xFF0000)|r[1]|r[2]<<8)
            if t: Q.append((t[0],t[1],frm))
            if op==0xD2: continue
        cd=o['cond']; nx=AD.get(o['off']+n,(i,k+1))
        if cd and cd[0][1][0]=='bit' and not (0<=op<=0x2F):
            _,a,bt,val=cd[0][1]; t=AD.get(cd[0][0]); f=(a,bt)
            yes,no=(t,nx) if val==1 else (nx,t)      # yes = place reached when the bit is set
            if no: Q.append((no[0],no[1],frm))
            if yes:
                if TEMP(a) or f in bits: Q.append((yes[0],yes[1],frm))
                else: pend[f].add(('op',yes[0],yes[1],frm))
            continue
        for c in cd:
            t=AD.get(c[0])
            if t: Q.append((t[0],t[1],frm))
        Q.append((nx[0],nx[1],frm))
    return rooms,locs,bits,ops_,pend,par
def why(rooms,locs,kind,n):
    out=[]
    import re
    while len(out)<40:
        f=(rooms if kind=='L' else locs).get(n)
        out.append('%s%d <- %s'%(kind,n,f))
        m=re.search(r'(L|stop)(\d+)$',f or '')
        if not m: break
        kind,n=('L' if m[1]=='L' else 'S'),int(m[2])
    return ' ; '.join(out)
if __name__=='__main__':
    print('bits set by movement scripts, $7045 up:',sorted(('%04X.%d'%(a,x),s) for a,x,s in actbits)[:60])
    DBG={3090,1386,1390,1391}
    for name,ban in (('nothing banned',set()),('no 331 Mallow',{331}),('no 2448 Geno',{2448}),('no 2448, no 2437',{2448,2437}),('no 1331 Bowser',{1331})):
        ro,lo,bi,op,pe,pa=reach(ban=ban|DBG)
        print('==',name,'rooms',len(ro),'stops',len(lo),'bits',len(bi),'| 202:',202 in ro,'232:',232 in ro,'76:',76 in ro,'Moleville stop 24:',24 in lo)
        if ban and 202 in ro: print('   ',why(ro,lo,'L',202))
