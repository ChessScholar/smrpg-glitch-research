"""fields of a room that lead somewhere (scripts with a room change or map command). usage: fx.py room..."""
import sys; sys.path.append('../../smrpg-hunt-early3/scripts')
import smrpg_static as S, smrpg_events as E, json
from paths import *
R=S.Rom(ROMS['JP']); L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']
for r in map(int,sys.argv[1:]):
    print(r,L[r]); m,en,fs=R.fields(r); by={}
    for f in fs: by.setdefault(f['event'],[]).append((f['x'],f['y']))
    for k,v in by.items():
        try: ops=[o['raw'] for o in E.decode_event(R,k)[2]]
        except Exception as z: ops=['?']
        print('  field',k,v[:6],' '.join(o for o in ops if o[:2] in('68','4b','da','de','fd','d8','dc'))[:150])
    for x in R.exits(r): print('  exit',x['dest'],'type',x['type'],(x['x'],x['y']))
