# every script command that opens a menu: 4F xx and FD 4C xx (tutorials), per ROM
import sys
from paths import ROMS
import smrpg_events as E, smrpg_static as S
from collections import defaultdict
t=sys.argv[1]; rom=S.Rom(ROMS[t]); d=defaultdict(list)
for i in range(4096):
    for o in E.decode_event(rom,i)[2]:
        r=o['raw']
        if o['op'] in (0x4E,0x4F) or r.startswith('fd4c') or r.startswith('fd4a') or r.startswith('fd4b'): d[r].append(i)
for k in sorted(d): print(t,k,len(d[k]),d[k][:8])
