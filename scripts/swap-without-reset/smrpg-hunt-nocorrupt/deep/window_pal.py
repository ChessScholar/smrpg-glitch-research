# event commands 88/89 (add an upload effect / palette effect, no cap): who uses them, and how full each room's own lists are
import os,sys
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here+'/../scripts'); os.chdir(here+'/../scripts')
from wm import D,homes
from absfind import r
use={}
for ev,ops in D.items():
    for o in ops:
        raw=bytes.fromhex(o['raw'])
        if raw[0] in (0x88,0x89) or (raw[0]==0xFD and raw[1] in (0x88,0x89,0x8A,0x8B)):
            use.setdefault(ev,[]).append('%06X:%s'%(o['off'],o['raw']))
for ev in sorted(use): print(ev,use[ev][:8],len(use[ev]),sorted(homes(ev))[:8])
