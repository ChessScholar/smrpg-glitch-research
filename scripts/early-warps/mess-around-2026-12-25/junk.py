"""junk.py : what survives a console Reset and changes the next game?
Fill the memory a Reset leaves alone (WRAM 7E:1D00+, 7F, BW-RAM 40:2000+) with junk, press Reset, load a preset,
play one fixed button script, compare with the same run over zero fill. python junk.py worker first last"""
import sys, os, glob, shutil, random, time
from paths import *
import lab, rx
w=int(sys.argv[1]); first=int(sys.argv[2]); last=int(sys.argv[3])
dll=os.path.join(OUT,'junk','core%d.dll'%w); shutil.copy(CORE,dll)
lab.CORE=dll; e=lab.emu('JP')
def srm(n):
    f=[x for x in os.listdir(SAVES) if x.startswith('%03d'%n)][0]
    return open(os.path.join(SAVES,f),'rb').read()
def fill(kind,regions):
    rnd=random.Random(kind if isinstance(kind,int) and kind>255 else 1)
    def b(): return kind if kind<256 else rnd.randrange(256)
    if 'W' in regions:
        for i in range(0x1D00,0x10000): e.wram[i]=b()
    if 'X' in regions:
        for i in range(0x10000,0x20000): e.wram[i]=b()
    if 'B' in regions:
        for i in range(0x2000,len(e.bwram)): e.bwram[i]=b()
def sample():
    return (e.room(), bytes(e.iram[0x30:0x38]), bytes(e.bwram[0x3000:0x3100]), bytes(e.bwram[0x3100:0x3200]), bytes(e.bwram[0x2000:0x2008]),
            bytes(e.wram[0x91B:0x929]), bytes(e.wram[0x1F800:0x1F8B5]), bytes(e.bwram[0x2D20:0x2ECC]), bytes(e.bwram[0x3D80:0x3DC0]))
NAMES=['room','party','flags7000','vars7100','mario','menulist','bag','objbits','boxbits']
def boot(n,kind,regions):
    d=srm(n)
    for i in range(0x2000): e.bwram[i]=d[i]
    fill(kind,regions); e.lib.retro_reset(); e.frame=0
def run(n,kind,regions,script=None):
    boot(n,kind,regions); S=[]
    if script is None:       # first run also makes the script
        script=[('',30)]; e.step('',30); ok=False
        for i in range(1,300):
            k='S' if (i%3==0 and i<12) else 'A'
            for s in ((k,2),('',40)): e.step(*s); script.append(s)
            if i%4==0 and e.room()!=0 and rx.controllable(e): ok=True; break
        if not ok: return None,None
        rnd=random.Random(n)
        tail=[('',30),('X',2),('',90),('B',2),('',90)]
        for i in range(60): tail.append((rnd.choice(['R','L','U','D','RY','LY','UY','DY','A','B','RB','UB','LB','DB']),rnd.choice([4,12,30]))); tail.append(('',rnd.choice([2,10])))
        tail+=[('X',2),('',90),('A',2),('',60),('B',2),('',40),('B',2),('',90)]
        n0=len(script); script=script+tail
        boot(n,kind,regions)
    for i,s in enumerate(script):
        e.step(*s); S.append((e.frame,)+sample())
    return script,S
def rng(a,b,base=0):
    d=[j for j in range(len(a)) if a[j]!=b[j]]; out=[]
    for j in d:
        if out and out[-1][1]==j-1: out[-1][1]=j
        else: out.append([j,j])
    return ' '.join('%X-%X'%(x+base,y+base) if x!=y else '%X'%(x+base) for x,y in out[:14])+(' ...%d bytes'%len(d) if len(out)>14 else '')
if __name__=='__main__':
    log=open(os.path.join(OUT,'junk','log%d.txt'%w),'w')
    for n in list(range(first,last+1,int(sys.argv[4]) if len(sys.argv)>4 else 1)):
        t=time.time(); script,base=run(n,0,'WXB')
        if script is None: print(n,'never got control',file=log,flush=True); continue
        ctl=len(script)-130                      # index of the first sample with control
        for kind in (255,1000):
            _,S=run(n,kind,'WXB',script)
            a,b=base[ctl],S[ctl]; at=[(NAMES[i],rng(a[i+1],b[i+1])) if i else ('room',a[1],b[1]) for i in range(len(NAMES)) if a[i+1]!=b[i+1]]
            print('%03d fill %d at control: %s'%(n,kind,at or 'same'),file=log,flush=True)
            seen=set(x[0] for x in at)
            for a,b in zip(base[ctl:],S[ctl:]):
                for i in range(len(NAMES)):
                    if a[i+1]!=b[i+1] and NAMES[i] not in seen:
                        seen.add(NAMES[i]); print('      frame %d of %d: %s %s'%(a[0],base[-1][0],NAMES[i],rng(a[i+1],b[i+1]) if i else (a[1],b[1])),file=log,flush=True)
        print('   %.0fs'%(time.time()-t),file=log,flush=True)
