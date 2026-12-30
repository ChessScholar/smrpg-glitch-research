# every join/leave command in all events, with the flag tests above it; who uses party capacity (cmd 37) and in-party tests
import sys; sys.path.insert(0,'.')
import smrpg_events as E, smrpg_static as S
from paths import ROMS
import ctx
rom=S.Rom(ROMS['US'])
hit=[];cap=[]
for ev in range(4096):
    try: b,s,ops=E.decode_event(rom,ev)
    except Exception: continue
    for i,o in enumerate(ops):
        r=o['raw'].replace(' ','').lower()
        if r[:2]=='36': hit.append((ev,r,i))
        if r[:2]=='37' : cap.append(ev)
print('36:',hit); print('37:',sorted(set(cap)))
