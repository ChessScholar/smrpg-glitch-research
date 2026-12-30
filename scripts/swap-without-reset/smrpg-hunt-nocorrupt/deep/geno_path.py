import sys
_a=sys.argv[1:]; sys.argv=sys.argv[:1]
from geno_step import *
def go(l,x,y,targets):
    m=R.level_solidity(l); s=S.cell_index(x,y)
    A=bfs(m,[s],45); C=bfs(m,[s],67)
    t=lambda i: 'old' if i in A else 'step' if i in C else 'NO'
    print('L%d %s from (%d,%d) floor %s: %d cells / %d with step'%(l,LN[l][:40].encode('ascii','replace').decode(),x,y,T[m[s]&0x3FF]['floor_px'],len(A),len(C)))
    for n,(tx,ty) in targets: print('    %-14s (%d,%d) %s floor %s'%(n,tx,ty,t(S.cell_index(tx,ty)),T[m[S.cell_index(tx,ty)]&0x3FF]['floor_px']))
def all_t(l):
    out=[]
    for f in R.fields(l)[2]: out.append(('ev%d'%f['event'],(f['x'],f['y'])))
    for x in R.exits(l): out.append(('exit%s%d'%('L' if x['type']==0 else 'W',x['dest']),(x['x'],x['y'])))
    for g in R.npcs(l):
        for it in g['instances']: out.append((('npc' if g['engage']==0 else 'box' if g['engage']==1 else 'pack')+str(it.get('event',it.get('pack'))),(it['x'],it['y'])))
    return out
if __name__=='__main__':
    for a in _a:
        l,x,y=map(int,a.split(',')); go(l,x,y,all_t(l))
