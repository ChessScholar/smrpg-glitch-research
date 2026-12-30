"""enter map spots of the blank-slot file. usage: late.py TAG spot..."""
from lab import *
import json,sys
tag=sys.argv[1]; L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']; M=json.load(open(os.path.join(OUT,'ffuse_%s_map.json'%tag))); e=emu(tag); s=pickle.load(open(os.path.join(OUT,'ffuse_%s_map.st'%tag),'rb'))
for k in (sys.argv[2:] or sorted(M,key=int)):
    q=M[k]; e.load(s)
    for d in q: e.step(d,3 if d=='A' else 6); e.step('',260 if d=='A' else 150)
    e.step('A',3); e.step('',500); r=e.room()
    if e.wram[0xB]!=0xC3: print(k,q,'-> room',r,L[r][:44],'free' if controllable(e) else 'scene',flush=True)
