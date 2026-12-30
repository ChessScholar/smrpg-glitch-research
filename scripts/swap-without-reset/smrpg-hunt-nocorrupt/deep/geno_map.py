import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
import smrpg_static as S
from paths import ROMS
R=S.Rom(ROMS['JP']); R.cache_dir='../../smrpg-hunt-early3/scripts'; T=R.solid_tiles()
def cell(m,x,y):
    i=S.cell_index(x,y)
    if not(0<=i<4193): return '  . '
    v=m[i]&0x3ff; t=T[v]
    if m[i]==0: return '  . '
    s='%3d'%t['floor_px'] if not t['solid'] else ' ##'
    if t['ohh']: s+='^'
    elif t['stairs']: s+='s'
    elif t['conv']: s+='c'
    elif t['door']: s+='d'
    elif any(t[k] for k in('edge_nw','edge_ne','edge_sw','edge_se')): s+='e'
    else: s+=' '
    return s
def show(l,x0,x1,y0,y1):
    m=R.level_solidity(l)
    print('room',l,'     '+' '.join('%4d'%x for x in range(x0,x1+1)))
    for y in range(y0,y1+1):
        print('%3d '%y+('  ' if y&1 else '')+' '.join(cell(m,x,y) for x in range(x0,x1+1)))
if __name__=='__main__':
    a=list(map(int,sys.argv[1:])); show(*a)
