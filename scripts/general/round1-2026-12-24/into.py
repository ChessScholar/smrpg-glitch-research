# into.py level...: every way into a level (exits, event warps) with the source rooms
import sys,csv
from who import *
def into(L):
    out=[]
    for a in range(512):
        for e in rom.exits(a):
            if e['type']==0 and e['dest']==L: out.append('exit from L%d (%s) -> %d,%d,%d'%(a,rom.level_name(a),e['dx'],e['dy'],e['dz']))
    for ev in range(4096):
        try: ops=decode_event(rom,ev)[2]
        except Exception: continue
        for o in ops:
            w=o.get('warp')
            if w and w['level']==L: out.append('ev%d %s entr=%s -> %d,%d,%d'%(ev,sorted(homes[ev]),w['entrance'],w['x'],w['y'],w['z']))
    return out
if __name__=='__main__':
    for L in map(int,sys.argv[1:]):
        m,en,f=rom.fields(L); print('=== L%d %s entrance ev%s'%(L,rom.level_name(L),en))
        for x in into(L): print('  ',x)
