# every way into a room: exits and script warps. usage: into.py 10
from scan import E,R,H
import sys
for a in map(int,sys.argv[1:]):
    print('L%d %s, entrance event %d'%(a,R.level_name(a),R.fields(a)[1]))
    for n in range(510):
        for x in R.exits(n) or []:
            if x.get('dest')==a and not x.get('world') and x.get('type',0)!=1: print('  exit from L%d'%n,{k:x[k] for k in ('x','y','z') if k in x})
    for ev,(b,cm) in E.items():
        for o,c in cm:
            if c[0]==0x68 and (c[1]|c[2]<<8)&0x1FF==a: print('  warp in ev%d %06X entrance %s'%(ev,o,bool(c[2]&0x80)),sorted({x[1] for x in H[ev]})[:3])
