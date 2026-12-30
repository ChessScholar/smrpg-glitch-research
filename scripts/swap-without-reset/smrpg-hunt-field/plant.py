"""plant.py : FORCED faults, to prove the alarms work. Save 002 (Bandit's Way) with a boosted party. Each fault runs in its own copy of the same moment."""
from field import *
def rom_of(e): return (C.c_ubyte*0x400000).from_address(C.addressof(e.iram)+0x5000)
def run(name,want,f,n=240,k=''):
    e.load(st); w=FieldWatch(e); 
    for _ in range(40): e.step(''); w.step()
    if f: f(w)
    for i in range(n): e.step(k if i%20<4 else ''); w.step()
    got=[h for h in w.hits if not h[0].startswith(HARD_SKIP)]; ok=(any(h[0]==want for h in got) if want else not got); print('ok  ' if ok else 'MISS',name,[h[:2] for h in got][:2]); return ok
e=emu('JP'); Rm=rom_of(e); e.load(state('JP',int(sys.argv[1]) if len(sys.argv)>1 else 2)); e.step('',60); st=e.save(); bw=e.bwram
def sb(a,v): bw[a]=v
def ev56(num):       # replace the script of the first floor or touch event that runs: use event 80 in the open, started by a background thread is not possible, so patch the room's own object script slot
    def g(w):
        bw[0x30A8]=num
    return g
r=[run('nothing planted',None,None), run('walking about, nothing planted',None,None,400,'R'),
 run('bad object number 38h','object-number',lambda w:sb(0x30A8,0x38)), run('Swap bit set','SWAP',lambda w:sb(0x3062,bw[0x3062]|4)),
 run('Swap bit set: also a story bit no script here writes','story-bit',lambda w:sb(0x3062,bw[0x3062]|4)),
 run('7062 overwritten the way object 56 does it (7049, 7050, 7056 too)','story-bit',lambda w:[sb(0x3000+a,v) for a,v in ((0x62,0xE4),(0x49,0),(0x50,0x12),(0x51,0x34),(0x56,1),(0x57,2))]),
 run('party grows by one','party-gain',lambda w:(e.iram.__setitem__(0x32,e.iram[0x32]+1))), run('write past the room object table','spare-memory',lambda w:sb(0x2F10,bw[0x2F10]^0xFF)),
 run('coins change in the pause menu','menu-coins',lambda w:[(e.step(b),w.step()) for b in ['X']*3+['']*90]+[e.wram.__setitem__(S+0xAF,(e.wram[S+0xAF]+5)&255)]),
 run('movement record list too long','record-list',lambda w:e.iram.__setitem__(0x109,21)),
 run('story flag of the Booster Tower set','story-bit',lambda w:sb(0x3053,bw[0x3053]^0x40))]
print('all fire' if all(r) else 'NOT ALL','%d of %d'%(sum(r),len(r)))
