# Fresh driver for the disproof: buttons and console Reset only. Peeks at memory to steer, never writes game or save memory.
from hook import *
import pickle,random,struct
NM=['Mario','Peach','Bowser','Geno','Mallow']
def off(s): v=(sum(s[:0x7FC])+s[0x7FC]+256*s[0x7FD]-0xFFFF)%65536; return v-65536 if v>32767 else v
class G(Emu):
    def __init__(s,card=None):
        super().__init__(os.path.join(H,'snes9x_libretro.dll'),os.path.join(H,'jp.sfc'),os.path.join(H,'sys')); s.resets=0; s.keys=[]
        if card is not None:      # card goes in before power-on
            d=open(card,'rb').read(); C.memset(C.addressof(s.bwram),0xFF,len(s.bwram)); C.memmove(s.bwram,d,min(len(d),len(s.bwram))); s.lib.retro_reset()
    def slot(s,n): return bytes(s.bwram[0x800*(n-1):0x800*n])
    def card(s): return bytes(s.bwram[:0x2000])
    def reset(s): s.lib.retro_reset(); s.resets+=1
    def r(s,b,n=1,w=0): s.step(b,n); s.step('',w) if w else None
    def z(s): return s.u16(s.bwram,0x2004)
    def party(s): n=s.iram[0x32]; return [s.iram[0x33+i] for i in range(min(n,9))]
    def coins(s): return s.u16(s.wram,0x1F8AF)
    def mode(s): return s.wram[0xB]
    def thr(s): return s.iram[0x16C]
    def stat(s,k): b=bytes(s.wram[0x1F800+0x14*k:0x1F814+0x14*k]); return dict(lv=b[0],hp=b[1]|b[2]<<8,mx=b[3]|b[4]<<8,exp=b[10]|b[11]<<8)
    def info(s): return 'room %X pos %s party %s coins %d mode %02X thr %02X f %d'%(s.room(),s.pos(),s.party(),s.coins(),s.mode(),s.thr(),s.frame)
    def raw(s):
        s.grab=True; st=s.save(); s.step('',1); s.load(st); s.grab=False; return s.last
    def dump(s,n): pickle.dump((lambda t:(t[0].raw,t[1]))(s.save()),open(os.path.join(H,'st',n),'wb'))
    def get(s,n): s.load(pickle.load(open(os.path.join(H,'st',n),'rb')))
def rgb(raw):
    d,w,h,p=raw; o=[]
    for y in range(h):
        v=struct.unpack_from('<%dH'%w,d,y*p); o.append(b''.join(bytes(((c>>11)*255//31,(c>>5&63)*255//63,(c&31)*255//31)) for c in v))
    return o,w,h
def sheet(raws,path,cols=4):
    im=[rgb(r) for r in raws]; w=max(i[1] for i in im); h=max(i[2] for i in im); rows=[]
    for a in range(0,len(im),cols):
        g=im[a:a+cols]
        for y in range(h+3): rows.append(b'\0'+b''.join((i[0][y] if y<i[2] else b'\xff'*(3*i[1]))+b'\xff'*(3*(w+3-i[1])) for i in g)+b'\xff'*(3*(w+3)*(cols-len(g))))
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',(w+3)*cols,len(rows),8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
def still(e,b,mx=400):      # hold a direction until Mario stops
    p=None; n=0
    for i in range(mx):
        q=e.pos()[:2]; e.r(b); n=n+1 if e.pos()[:2]==q else 0
        if n>=8: return
def corner(e,tap=5):
    while e.thr(): e.r('')
    e.r('',60); e.r('U',tap); still(e,'L'); still(e,'U'); still(e,'L'); still(e,'U')
class P(G):           # the player: only the written steps, with small random timing errors
    def __init__(s,card,seed=0): super().__init__(card); s.rn=random.Random(seed); s.cur=1
    def j(s,a,b): return s.rn.randint(a,b)
    def files(s):     # from power-on or Reset to file select
        s.r('',s.j(325,345)); n=0; tr=[]
        for i in range(1500):
            m=s.mode(); tr.append((i,'%02X'%m)) if not tr or tr[-1][1]!='%02X'%m else 0; s.r('S' if i%40<2 and (n==1 or n==2 and m==0xC0) else '')
            if m==0xC3 and n==0: n=1
            if m==0xC0 and n==1: n=2
            if m==0xC3 and n==2: s.r('',195+s.j(0,15)); s.cur=1; return
        raise Exception('no file select %s'%tr)
    def at(s): return 1+s.wram[0x929]+2*(s.wram[0x92A]-1)      # where Mario stands on the file screen
    def move(s,a,b):
        for i in range(6):
            a=s.at()
            if a==b: return
            s.r('R' if (a-b)%2 else ('D' if b>2 else 'U'),2,28+s.j(0,5))
        raise Exception('cursor %d'%s.at())
    def loadf(s,n,up=False):
        s.move(1,n); s.r('A',2); s.cur=n
        for i in range(500):
            s.r('U' if up else '')
            if s.room() and s.mode()==0xC0 and s.thr()==0 and s.z()>>4==0: return
        raise Exception('load failed '+s.info())
    def b9(s): return s.u16(s.bwram,0x2000+0x60*9+4)>>4
    def menu(s,h=3):      # B under the block with Up held, wait for the save screen
        s.r('UB',h); 
        for i in range(400):
            s.r('U' if i<30 else '')
            if s.mode()==0xC3: s.r('',165+s.j(0,20)); return
        raise Exception('missed the block '+s.info())
    def topjump(s,jit=2):
        p=s.b9()
        for i in range(200):
            s.r('U'); q=s.b9()
            if q<p and p>=11: break
            p=q
        s.r('U',s.j(0,jit)) if jit else 0; s.menu()
    def quick(s,lo=5,hi=7): s.r('U',s.j(lo,hi)); s.menu()
    def saveto(s,n):
        same=n==s.cur; old=s.slot(n); filled=old[0]!=0xFF; s.move(s.cur,n); s.r('A',2,30+s.j(0,5))
        if s.slot(n)==old and (filled and not same): s.r('U',2,20+s.j(0,5)); s.r('A',2,40)
        s.r('',30); return s.slot(n)!=old
    def reboot(s): s.reset(); s.files()
def df(a,b): return ['%X:%02X>%02X'%(i,a[i],b[i]) for i in range(0x800) if a[i]!=b[i]]
# ---- every button and Reset is written down, so the whole run can be played again from power-on without save states
def _step(s,b='',n=1):
    if n<=0: return
    Emu.step(s,b,n); g=getattr(s,'log',None); s.log=(g,b,n)
def _save(s): return Emu.save(s)+(getattr(s,'log',None),s.resets,getattr(s,'cur',1))
def _load(s,t): Emu.load(s,t[:2]); s.log=t[2]; s.resets=t[3]; s.cur=t[4]
def flat(g):
    o=[]
    while g:
        if g[1]=='LIST': o+=g[2][::-1]; g=g[0]; continue
        o.append((g[1],g[2])); g=g[0]
    return o[::-1]
G.step=_step; G.save=_save; G.load=_load
def _dump(s,n): t=s.save(); pickle.dump((t[0].raw,t[1],flat(t[2]),t[3],t[4]),open(os.path.join(H,'st',n),'wb'))
def _get(s,n):
    t=pickle.load(open(os.path.join(H,'st',n),'rb'))
    if len(t)==2: t=t+([('OLD',0)],0,1)
    s.load((t[0],t[1],(None,'LIST',t[2]),t[3],t[4]))
G.dump=_dump; G.get=_get
def _reset(s): s.lib.retro_reset(); s.resets+=1; s.log=(getattr(s,'log',None),'RESET',0)
G.reset=_reset
