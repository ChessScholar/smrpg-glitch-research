from chain import *
P=lambda e,b,n=2,w=8:(e.step(b,n),e.step('',w))
def direct(e,s1,s2):
    """in the swap screen: swap spot s1 (picked in the left column, row s1-1) with spot s2 (right column, row s2-3)"""
    if e.wram[0x929]==0: P(e,'R',2,10)
    n=0
    while e.wram[0x92A]!=(s1-1)&0xFF and n<260: P(e,'D'); n+=1
    P(e,'L',2,10); a=cur(e); P(e,'A',2,12); P(e,'R',2,10); m=0
    while e.wram[0x92A]!=(s2-3)&0xFF and m<260: P(e,'D' if (s2-3-e.wram[0x92A])%256<128 else 'U'); m+=1
    P(e,'A',2,40); return n,m,a
rom={k:open(ROMS[k],'rb').read() for k in ('JP','US')}
loc=lambda e:e.wram[0x9E5]
def go(e,n): return n<57 and bool(rom[e.tag][0x3EF830+16*n+3]&0x40)
def mapto(e,want,lim=60):
    """breadth-first walk on the world map with buttons; leaves the emulator at `want`; returns the button path"""
    T=time.time(); Q=[(e.save(),'')]; seen={loc(e)}
    if loc(e)==want: return ''
    while Q and time.time()-T<lim:
        sv,p=Q.pop(0); e.load(sv); g=go(e,loc(e))
        for d in 'RULD'+('A' if g else ''):
            e.load(sv); e.step(d,4); e.step('',170 if d=='A' else 70)
            for _ in range(6):
                a=loc(e); e.step('',20)
                if loc(e)==a: break
            if loc(e) not in seen:
                seen.add(loc(e)); Q.append((e.save(),p+d))
                if loc(e)==want: return p+d
    print('   not reached',want,'seen',sorted(seen)); return None
def enter(e,n=60):
    e.step('A',3)
    for i in range(n):
        e.step('',15)
        if e.wram[0xB]==0xC0 and controllable(e): return True
    return False
fl=lambda e:bytes(e.bwram[0x3040:0x3200])
def fd(a,b): return ' '.join('%04X:%02X>%02X'%(0x7040+i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y) or 'nothing'
tb=lambda e,r:e.wram[0x3000+2*r]|e.wram[0x3001+2*r]<<8
def leaveinn(e):
    """from the card position out of the Moleville inn to the world map"""
    e.step('D',70); e.step('',120); goto(e,400,740)
    if e.wram[0xB]!=0xC3: e.step('D',40); e.step('DL',30)
    e.step('',240); return e.wram[0xB]==0xC3
