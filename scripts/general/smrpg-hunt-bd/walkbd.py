import sys,hl
from paths import ROMS
def run(t,verbose=True):
    b=open(ROMS[t],'rb').read(); w=lambda o:b[o]|b[o+1]<<8
    R=hl.table(t); FIX={}
    for i in range(0xE7):
        n=sorted({v for k,v in R[i][0] if k=='next' and isinstance(v,int)}); FIX[i]=n
    J={0x09:1,0x24:4,0x25:4,0x26:4,0x27:4,0x28:4,0x29:4,0x2A:4,0x2B:4,0x38:3,0x39:3,0x50:1,0x51:1,0x52:3,0x53:3,0x5F:2,0x60:2,0xA7:1,0xCE:6,0xCF:4,0xD0:2,0xD8:1,0x10:1,0x5D:3,0xDA:2}
    LEN={0x24:6,0x25:6,0x26:6,0x27:6,0x28:6,0x29:6,0x2A:6,0x2B:6,0x38:5,0x39:5,0x50:3,0x51:3,0x52:5,0x53:5,0x5F:4,0x60:4,0xA7:3,0xCE:8,0xCF:6,0xD0:4,0xD5:4,0xD8:3,0x10:3,0x47:4,0x64:3,0x5D:5,0xE1:4,0x68:4,0xDB:4,0xDA:5}
    STOP={0x07,0x09,0x11,0x48,0x65,0x5E,0xE2,0x02,0x42,0x4A,0x4B,0x4C,0x4D,0x62,0x82,0x94,0xB9,0xD7,0xA1}
    seen={}; cov={}; work=[]; bad=[]; tabs={}; hits=[]; fall={}
    def add(o,src): 
        if o not in seen: seen[o]=src; work.append(o)
    def root(bank,tab,rows,cols,name):
        for r in rows:
            p=bank|w(bank|(tab+2*r))
            for c in cols: cov[p+2*c]=cov[p+2*c+1]='T'; add(bank|w(p+2*c),'%s %d.%d'%(name,r,c))
    c2=b[0x20000:0x30000]; k=c2.find(b'\xAF')
    a0=[i for i in range(0xFFFC) if c2[i]==0xAF and c2[i+3]==0xC2 and c2[i+4:i+6]==b'\x85\xEA']; ap={c2[i+1]|c2[i+2]<<8 for i in a0}
    print(t,'C2 root pointer at',[hex(x) for x in ap]); A=w(0x20000|min(ap))
    root(0x350000,w(0x350000),range(512),range(8),'F5')
    T=w(0x3A6000); ev=(w(0x3A0000|T)-T)//2; print('battle event rows',ev)
    for r in range(ev):
        p=w(0x3A0000|(T+2*r)); nx=[w(0x3A0000|(T+2*q)) for q in range(ev)]; 
        c=0; tg=[]
        while 0x3A0000|(p+2*c) and (c==0 or (p+2*c<min(tg) and p+2*c not in nx)):
            tg.append(w(0x3A0000|(p+2*c))); add(0x3A0000|tg[-1],'EV %d.%d'%(r,c)); cov[0x3A0000|(p+2*c)]=cov[0x3A0001|(p+2*c)]='T'; c+=1
    T2=w(0x3A6002); p=w(0x3A0000|T2); c=0; tg=[]
    while c==0 or p+2*c<min(tg): tg.append(w(0x3A0000|(p+2*c))); add(0x3A0000|tg[-1],'BG %d'%c); c+=1
    n=(min(w(0x20000|(A+2*i)) for i in range(8))-A)//2; print('C2 rows',n,'bg entries',c)
    rs=sorted({w(0x20000|(A+2*i)) for i in range(n)})
    for i in range(n):
        p=w(0x20000|(A+2*i)); tg=[]; c=0
        while c==0 or (p+2*c<min(tg) and p+2*c not in rs): tg.append(w(0x20000|(p+2*c))); add(0x20000|tg[-1],'C2 %02X.%d'%(i,c)); c+=1
    LO={0x350000:0x350402,0x3A0000:0x3A60D0,0x20000:0x20000|A,0x360000:0x360000,0x370000:0x370000}
    def oplen(o):
        op=b[o]
        if op>=0xE7: return 0
        if op==0xBA: return 2+2*b[o+1]
        if op==0xC6: return 2+b[o+1]
        if op in LEN: return LEN[op]
        return {0x09:3,0x48:4,0x65:3}.get(op) or (FIX[op][-1] if FIX[op] else 1)
    def ok(o):
        bank=o&0xFF0000
        if o<LO[bank]: return False
        for _ in range(400):
            L=oplen(o)
            if not L or (o+L-1)&0xFF0000!=bank: return False
            if cov.get(o,'c') in('t','T'): return False
            if b[o] in STOP: return True
            o+=L
            if o in seen: return True
        return True
    pend=[]; ends={}
    def readtab(bank,ta,src,depth=1,fixed=None):
        key=(bank|ta,depth,fixed)
        if key not in tabs: tabs[key]=src; pend.append(key)
    def step():
        global_done=False
        pend.sort(key=lambda k:-k[0]); 
        key=pend.pop(); ta,depth,fixed=key; bank=ta&0xFF0000; src=tabs[key]; c=0; tg=[]; why='256'
        while c<256:
            o=ta+2*c; v=bank|w(o)
            if cov.get(o) not in (None,'t','T') : why='code'; break
            if tg and o>=min([x for x in tg if x>ta] or [1<<30]): why='first target'; break
            if c and any(k[0]==o for k in tabs): why='next table'; break
            if depth==1:
                if not ok(v): why='bad entry'; break
                cov[o]=cov[o+1]='t'; add(v,'tab %06X[%d] from %s'%(ta,c,src))
            else:
                if v<LO[bank]: why='bad entry'; break
                if fixed is None: cov[o]=cov[o+1]='t'; readtab(bank,w(o),'%06X[%d] '%(ta,c)+src)
                else:
                    q=v+fixed
                    if not ok(bank|w(q)): why='bad entry'; break
                    cov[o]=cov[o+1]='t'; cov.setdefault(q,'t'); cov.setdefault(q+1,'t'); add(bank|w(q),'obj %06X[%d]+%d from %s'%(ta,c,fixed,src))
            tg.append(v); c+=1
        ends[key]=(c,why)
    while work or pend:
        if not work: step(); continue
        o=work.pop(); s0=o
        while True:
            op=b[o]; bank=o&0xFF0000; ch=None
            if op>=0xE7: bad.append((o,op,s0,seen[s0])); break
            if op==0xBA: L=2+2*b[o+1]
            elif op==0xC6: L=2+b[o+1]
            elif op in LEN: L=LEN[op]
            elif op==0x09: L=3
            elif op==0x48: L=4
            elif op==0x65: L=3
            elif FIX[op]: L=FIX[op][-1]; 
            else: L=1
            if op not in LEN and len(FIX[op])>1 and op not in(0xBA,0xC6): fall.setdefault(op,FIX[op])
            for i in range(L):
                cov.setdefault(o+i,'c' if i==0 else 'o%02X+%d@%06X'%(op,i,o))
            cov[o]='c'
            if op==0xBD: hits.append((o,w(o+1),s0,seen[s0]))
            if op in J: add(bank|w(o+J[op]),'%06X:%02X <- %s'%(o,op,seen[s0][:60]))
            if op==0x47 or op==0x48: readtab(bank,w(o+2),'%06X:%02X'%(o,op))
            if op in(0x64,0x65): readtab(bank,w(o+1),'%06X:%02X'%(o,op))
            if op==0x68: readtab(bank,w(o+1),'%06X:68'%o,2,b[o+3])
            if op==0xDB: readtab(bank,w(o+1),'%06X:DB'%o,2)
            if op==0xE1: # battle event sub
                add(0x3A0000|w(0x3A0000|((w(0x3A0000|(w(0x3A6000)+2*w(o+1)))+b[o+3])&0xFFFF)),'%06X:E1'%o)
            if op in STOP: break
            o+=L
            if o in seen: break
            seen[o]=seen[s0]
    return dict(b=b,seen=seen,cov=cov,bad=bad,hits=hits,tabs=tabs,ends=ends,oplen=oplen,fall=fall,FIX=FIX)
if __name__=='__main__':
    for t in ('US','JP'):
        r=run(t); b=r['b']; cov=r['cov']
        print(t,'commands walked',sum(v=='c' for v in cov.values()),'bytes',len(cov),'pointer tables',len(r['tabs']),'ended by',dict(__import__('collections').Counter(v[1] for v in r['ends'].values())),'empty',sum(v[0]==0 for v in r['ends'].values()),'multi-length ops',{'%02X'%k:v for k,v in r['fall'].items()})
        print(' $BD commands:',[('%06X'%o,hex(p),'%06X'%s,src[:90]) for o,p,s,src in r['hits']])
        print(' ran into invalid command:',len(r['bad']),[('%06X:%02X'%(o,op),'%06X'%s,src[:70]) for o,op,s,src in r['bad']][:14])
        for lo,hi in ((0x350000,0x360000),(0x3A6000,0x3B0000),(0x2E654 if t=='US' else 0x2E600,0x30000)):
            x=[o for o in range(lo,hi) if b[o]==0xBD]; un=[o for o in x if o not in cov]; print('  BD as operand/table:',len(x)-len(un)-sum(cov.get(o)=='c' for o in x))
            print(' %06X-%06X covered %.1f%%'%(lo,hi,100*sum(o in cov for o in range(lo,hi))/(hi-lo)),'BD bytes',len(x),'not walked',len(un),['%06X'%o for o in un][:60])
