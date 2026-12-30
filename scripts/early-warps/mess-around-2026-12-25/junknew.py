"""New Game after a Reset over junk memory: same button script over zero, FF and random leftovers."""
import sys, os, shutil, random
sys.argv=['junk.py',sys.argv[1],'0','0',sys.argv[2]]
import junk as J
from junk import e, NAMES, sample, rng, OUT
def go(kind,card,seed,frames=9000):
    d=J.srm(0) if card=='preset' else b'\xff'*0x2000
    for i in range(0x2000): e.bwram[i]=d[i]
    J.fill(kind,'WXB'); e.lib.retro_reset(); e.frame=0; S=[]; rnd=random.Random(seed); e.step('',400)
    if card=='preset':       # file select: go up to New Game
        for k in ('S','S','A','U','U','U','A'): e.step(k,3); e.step('',60)
    while e.frame<frames:
        k=rnd.choice(['A','A','A','B','Y','S','R','L','U','D','RB']); e.step(k,3); e.step('',rnd.choice([8,20,40])); S.append((e.frame,)+sample())
    return S
card=sys.argv[4]; base=go(0,card,5); out=[]
for kind in (255,1000):
    S=go(kind,card,5); seen=set()
    st=next((i for i,a in enumerate(base) if a[1]!=0),0)
    out.append('%s fill %d: first room at frame %d, last room %03X party %s'%(card,kind,base[st][0],base[-1][1],base[-1][2].hex()))
    for a,b in zip(base[st+20:],S[st+20:]):
        for i in range(len(NAMES)):
            if a[i+1]!=b[i+1] and NAMES[i] not in seen: seen.add(NAMES[i]); out.append('   frame %d %s %s'%(a[0],NAMES[i],rng(a[i+1],b[i+1]) if i else (a[1],b[1])))
print('\n'.join(out))
