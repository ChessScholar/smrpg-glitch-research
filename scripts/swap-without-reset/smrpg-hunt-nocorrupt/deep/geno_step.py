# Rooms where standing on a fled enemy (its body height + 45 px jump) reaches floor cells a plain 45 px jump does not.
# Static, cells only: no walls-by-edge, no moving things, assumes the enemy can be lured to any reached cell.
import sys,os,json
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
import smrpg_static as S
from paths import ROMS
from absfind import r
from wm import D
R=S.Rom(ROMS['JP']); R.cache_dir='../../smrpg-hunt-early3/scripts'; T=R.solid_tiles()
LN=json.load(open('names.json'))['LevelNames']
J=45
def h(npc):
    v=r[0x1DB800+7*npc+5]&0x1F
    return (v+1)*2 if v else 1
arr={}
for l in range(512):
    for x in R.exits(l):
        if x['type']==0: arr.setdefault(x['dest'],set()).add((x['dx'],x['dy'],x['dz'],'exit L%d'%l))
for i,ops in D.items():
    for o in ops:
        b=bytes.fromhex(o['raw'])
        if b[0]==0x68: arr.setdefault((b[1]|b[2]<<8)&0x1FF,set()).add((b[3]&0x7F,b[4]&0x7F,b[5]&0x1F,'ev%d'%i))
def bfs(m,st,up):
    fl=lambda i:T[m[i]&0x3FF]['floor_px']; free=lambda i:m[i]!=0 and not T[m[i]&0x3FF]['solid']
    seen=set(i for i in st if free(i)); Q=list(seen)
    while Q:
        i=Q.pop()
        for j in S.neighbours(i).values():
            if j not in seen and free(j) and fl(j)-fl(i)<=up: seen.add(j); Q.append(j)
    return seen
if __name__=='__main__':
    for l in range(512):
        en=[(g['npc_id'],len(g['instances'])) for g in R.npcs(l) if g['engage']==2]
        if not en: continue
        try: m=R.level_solidity(l)
        except Exception as e: continue
        H=max(h(n) for n,_ in en)
        for a in sorted(arr.get(l,())):
            s=S.cell_index(a[0],a[1])
            if not 0<=s<4193: continue
            A=bfs(m,[s],J); C=bfs(m,[s],J+H)
            new=C-A
            if not new or not A: continue
            hit=[]
            for f in R.fields(l)[2]:
                c=S.cell_index(f['x'],f['y'])
                if c in new: hit.append('ev%d@%d,%d'%(f['event'],f['x'],f['y']))
            for x in R.exits(l):
                c=S.cell_index(x['x'],x['y'])
                if c in new: hit.append('exit->%s%d@%d,%d'%('L' if x['type']==0 else 'W',x['dest'],x['x'],x['y']))
            for g in R.npcs(l):
                if g['engage']==2: continue
                for it in g['instances']:
                    c=S.cell_index(it['x'],it['y'])
                    if c in new: hit.append('npc ev%s@%d,%d'%(it.get('event'),it['x'],it['y']))
            if hit: print('L%d %s | from %s (%d,%d) | H%d | old %d new %d | %s'%(l,LN[l][:34].encode('ascii','replace').decode(),a[3],a[0],a[1],H,len(A),len(new),' '.join(hit[:14])))
