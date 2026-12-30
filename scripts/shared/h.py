from base import *
import pickle,random,zlib,struct
ST=os.path.join(H,'st'); OUT=os.path.join(H,'out')
def png(e,name,scale=1):
    e.grab=True; e.step('',1); e.grab=False
    raw,w,h,p=e.last; rows=[]
    for y in range(h):
        r=bytearray(b'\0')
        for x in range(w):
            v=raw[y*p+2*x]|raw[y*p+2*x+1]<<8; r+=bytes(((v>>11)*255//31,(v>>5&63)*255//63,(v&31)*255//31))*scale
        rows+= [bytes(r)]*scale
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(os.path.join(OUT,name+'.png'),'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w*scale,h*scale,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
def sv(e,n): pickle.dump(e.save(),open(os.path.join(ST,n),'wb'))
def ld(e,n): e.load(pickle.load(open(os.path.join(ST,n),'rb')))
mode=lambda e: e.wram[0xB]
B=lambda e: bytes(e.wram[0x1F800:0x1F8CF])
def inf(e):
    b=B(e); f=lambda a,c: bytes(x for x in b[a:c] if x!=255).hex(' ')
    return 'f%d room %X pos %s mode %02X | LV%d HP %d/%d EXP %d eq %s | gear %s | item %s | key %s | coins %d FP %d/%d frog %d | name %s | BD-CE %s | sum %d'%(e.frame,e.room(),e.pos(),mode(e),b[0],b[1]|b[2]<<8,b[3]|b[4]<<8,b[10]|b[11]<<8,b[12:15].hex(' '),f(0x64,0x82),f(0x82,0xA0),f(0xA0,0xAF),b[0xAF]|b[0xB0]<<8,b[0xB1],b[0xB2],b[0xB3],b[0xB5:0xBD].hex(),b[0xBD:0xCF].hex(),sum(b))
def pr(e,k,h=2,w=20): e.step(k,h); e.step('',w)
def go(e,tx,ty,n=200,run='Y',tol=2):
    r=e.room()
    for i in range(n):
        x,y,_=e.pos(); k=('R' if x<tx-tol else 'L' if x>tx+tol else '')+('D' if y<ty-tol else 'U' if y>ty+tol else '')
        if not k: return True
        e.step(k+run,1)
        if e.room()!=r or mode(e)!=0xC0: return 'left'
    return False
def act(e,keys,n,until=None):
    """hold keys n frames, stop when room or mode changes"""
    k=(e.room(),mode(e))
    for i in range(n):
        e.step(keys,1)
        if (e.room(),mode(e))!=k: return 'chg %X %02X'%(e.room(),mode(e))
    return e.pos()
def idle(e): return mode(e)==0xC0 and controllable(e)
def fight(e,maxf=20000):
    """normal attacks only: mash A"""
    for i in range(maxf):
        if mode(e)!=0xC2: return i
        e.step('A' if i%8<2 else '',1)
    return -1
def mash(e,maxf=20000,k='A'):
    """mash A through scenes until Mario can be moved; fights are fought with A"""
    for i in range(maxf):
        e.step(k if i%12<2 else '',1)
        if i%40==39 and mode(e)==0xC0 and e.iram[0x113]==0xFF and controllable(e): return i
    return -1
def bowser(e,key='R',maxf=20000,wait=20):
    t=0; hp=lambda: e.wram[0xFD11]|e.wram[0xFD12]<<8
    while mode(e)==0xC2 and t<maxf:
        if e.bwram[0x2108]==2 and hp()>0:
            e.step('',wait); pr(e,'A',2,20); pr(e,key,2,16); pr(e,'A',2,30); t+=100
        else:
            e.step('A' if (t%8<2 and (hp()==0 or e.bwram[0x2108]!=2)) else '',1); t+=1
    return t
def tofight(e,keys='URY',n=600):
    for i in range(n):
        e.step(keys if i%200<150 else 'A' if i%8<2 else '',1)
        if mode(e)==0xC2: return True
    return False
def path(e,L,tries=4,run='Y'):
    for q in L:
        for t in range(tries):
            r=go(e,q[0],q[1],q[2] if len(q)>2 else 150,run)
            if r=='left': return 'left %X %02X %s'%(e.room(),mode(e),e.pos())
            if r: break
            if e.iram[0x113]!=0xFF: mash(e,2500)
        else: print('   stuck',q,e.pos())
    return e.pos()
def slotinfo(e,s):
    d=slot(e,s); n=''.join(chr(c) if 0 else '%02x'%c for c in d[0xB5:0xBA])
    ok=(sum(d[:0x7FC])&0xFFFF)^0xFFFF==(d[0x7FC]|d[0x7FD]<<8)
    return 'slot%d b0=%02X name %s room %X stars %d place %02X sum%s early %d'%(s+1,d[0],n,d[0x3C0]|d[0x3C1]<<8,d[0x4C5],d[0x4CF],'OK' if ok else 'BAD',sum(d[1:0x3C0]))
spot=lambda e: e.wram[0x9E5]
def leavepad(e):
    path(e,[(270,360),(290,382),(300,388)])
    for d in ('DR','R','D'):
        if mode(e)!=0xC3 and e.room()==16: act(e,d,90)
    e.step('',400); return '%02X mode %02X'%(spot(e),mode(e))
def mv(e,keys):
    o=[]
    for k in keys:
        a=spot(e)
        for t in range(3):
            pr(e,k,6 if k!='A' else 3,150 if k!='A' else 300)
            if spot(e)!=a or mode(e)!=0xC3: break
        o.append('%s>%02X'%(k,spot(e)))
    return ' '.join(o)
def scene(e,n=9000):
    seq=[];k=None;since=0
    for i in range(n):
        e.step('A' if i%12<2 and mode(e)!=0xC3 else '',1); q=(e.room(),mode(e),spot(e))
        if q!=k: seq.append((e.frame,'%X %02X %02X'%q)); k=q; since=0
        since+=1
        if mode(e)==0xC3 and since>400: break
        if i%40==39 and mode(e)==0xC0 and e.iram[0x113]==0xFF and since>100 and controllable(e): seq.append(('ctl',e.pos())); break
    return seq
def talknear(e,tries=30,dirs='URLD'):
    for t in range(tries):
        for d in dirs:
            e.step(d,3 if t%3 else 10); e.step('A',2); e.step('',12)
            if e.iram[0x113]!=0xFF or mode(e)!=0xC0: return True
    return False
def runaway(e,maxf=6000):
    """B then the run-away line, retried until the fight is over"""
    for i in range(maxf):
        if mode(e)!=0xC2: return i
        e.step('B' if i%30<2 else 'A' if 15<=i%30<17 else '',1)
    return -1
def walk(e,L,fl='A',run='Y',lim=150):
    """walk the points; fights are won (fl=A) or run from (fl=B)"""
    nf=0; r0=e.room()
    for q in L:
        for t in range(12):
            r=go(e,q[0],q[1],q[2] if len(q)>2 else lim,run,3)
            if r is True: break
            if mode(e)==0xC2:
                nf+=1; (fight if fl=='A' else runaway)(e)
                if mode(e)==0xC2: return 'fight stuck'
                mash(e,1500)
                if B(e)[1]<14: heal(e)
                if e.room()!=r0: return 'GAME OVER?'
            elif e.room()!=r0: return 'room %X, %d fights'%(e.room(),nf)
            elif e.iram[0x113]!=0xFF: mash(e,1500)
        else: return 'stuck at %s going to %s'%(e.pos(),q)
    return 'done %s %d fights'%(e.pos(),nf)

def heal(e):
    if 0x60 not in B(e)[0x82:0xA0]: return False
    for i in range(20):
        if idle(e): break
        e.step('',10)
    pr(e,'X',3,80); pr(e,'A',3,60); pr(e,'A',3,60); pr(e,'A',3,70)
    for i in range(6):
        if mode(e)==0xC0: break
        pr(e,'B',3,60)
    e.step('',30); return B(e)[1]
def runaway(e,maxf=6000):
    """B, Down (nigeru), B again until the fight is over"""
    t=e.frame
    while mode(e)==0xC2 and e.frame-t<maxf:
        if e.bwram[0x2108]==2: e.step('',12); pr(e,'B',2,14); pr(e,'D',2,10); pr(e,'B',2,40)
        else: e.step('',1)
    return e.frame-t
def road(e,L,fl=None):
    """like walk but steps keys if an entry is (keys,n)"""
    nf=0; r0=e.room()
    for q in L:
        for t in range(8):
            if isinstance(q[0],str): r=act(e,q[0],q[1]); r='left' if isinstance(r,str) else True
            else: r=go(e,q[0],q[1],100,'Y',1)
            if r is True: break
            if mode(e)==0xC2:
                nf+=1; (fl or runaway)(e); 
                for i in range(100):
                    e.step('',10)
                    if idle(e): break
                if B(e)[1]<13: heal(e)
                if e.room()!=r0: return 'GAME OVER',nf
            elif e.room()!=r0: return 'room %X'%e.room(),nf
            elif e.iram[0x113]!=0xFF: return 'scene',nf
        else: return 'stuck',e.pos(),q,nf
    return 'done',e.pos(),nf
bhp=lambda e: e.wram[0xFA91]|e.wram[0xFA92]<<8
def fight2(e,maxf=20000,low=9):
    """attack with A, eat a mushroom when HP is low"""
    t=e.frame; eaten=0
    while mode(e)==0xC2 and e.frame-t<maxf:
        if e.bwram[0x2108]==2:
            e.step('',12)
            if bhp(e)<=low and 0x60 in B(e)[0x82:0xA0] and eaten<8:
                pr(e,'X',2,24); pr(e,'X',2,24); pr(e,'X',2,40); eaten+=1
            else: pr(e,'A',2,16); pr(e,'A',2,40)
        else: e.step('A' if (e.frame//4)%6==0 and e.bwram[0x2108]!=2 else '',1)
    return e.frame-t
