"""button-only walker on the solidity map. go(e,R,cells) walks to the nearest of the target cells; stops on room change or a running script"""
import sys; sys.path.append('../../smrpg-hunt-early3/scripts')
from lab import *
import smrpg_static as S
from collections import deque
T=None
def rom(tag):
    global T
    R=S.Rom(ROMS[tag]); R.cache_dir='../../smrpg-hunt-early3/scripts'; T=R.solid_tiles(); return R
ctr=lambda c:(c[0]*32+16*(c[1]&1),c[1]*8)
ev=lambda e:e.iram[0x16C]&15
def settle2(e,n=3000,key='A'):
    for k in range(n):
        if ev(e)==0 and e.iram[0x115]==0 and e.iram[0x180]==1 and e.wram[0xB]==0xC0 and not e.in_battle(): return k
        e.step(key if k%24<2 else '',1)
    return None
def path(R,room,frm,to,avoid=(),up=8):
    m=R.level_solidity(room); fl=lambda i:T[m[i]&0x3FF]['floor_px']; free=lambda i:m[i]!=0 and not T[m[i]&0x3FF]['solid']
    near=[S.cell_index(x,y) for x in range(0,64) for y in range(0,128) if 0<=S.cell_index(x,y)<len(m) and free(S.cell_index(x,y))]
    a=min(near,key=lambda i:abs(ctr(S.cell_xy(i))[0]-frm[0])+2*abs(ctr(S.cell_xy(i))[1]-frm[1])); goal={S.cell_index(*c) for c in to}; av={S.cell_index(*c) for c in avoid}
    Q=deque([a]); pv={a:None}; end=None
    while Q:
        i=Q.popleft()
        if i in goal: end=i; break
        for j in S.neighbours(i).values():
            if j not in pv and j not in av and 0<=j<len(m) and (free(j) or j in goal) and fl(j)-fl(i)<=up: pv[j]=i; Q.append(j)
    if end is None: return None
    p=[]; i=end
    while i is not None: p.append(S.cell_xy(i)); i=pv[i]
    return p[::-1]
def go(e,R,to,avoid=(),up=8,run=''):
    r=e.room(); p=path(R,r,e.pos()[:2],to,avoid,up); m=R.level_solidity(r); fl=lambda c:T[m[S.cell_index(*c)]&0x3FF]['floor_px']; pc=None
    if p is None: return 'no path'
    for c in p:
        gx,gy=ctr(c); hop=pc is not None and fl(c)-fl(pc)>8; pc=c; tries=0
        for k in range(200 if hop else 70):
            if e.room()!=r: return 'room %d'%e.room()
            if ev(e): return 'event %d'%e.u16(e.iram,0x16E)
            if e.in_battle(): return 'battle'
            x,y,z=e.pos()
            if abs(x-gx)<=3 and abs(y-gy)<=2: break
            d=('L' if gx<x-1 else 'R' if gx>x+1 else '')+('U' if gy<y-1 else 'D' if gy>y+1 else '')
            if hop and z<fl(c)-4 and k%60<24: d+='B'
            elif hop and z<fl(c)-4 and k%60>=45: d=''
            e.step(d+run if d else '',1)
        else: return 'stuck at %s before %s'%(e.pos(),c)
    for d in ('U','D','L','R','UL','UR','DL','DR'):   # push into the exit
        s=e.save()
        for k in range(14):
            e.step(d+run if d else '',1)
            if e.room()!=r or ev(e): return 'room %d'%e.room() if e.room()!=r else 'event %d'%e.u16(e.iram,0x16E)
        e.load(s)
    return 'arrived'
