# shared helpers for assumptions.md (code reading only)
import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
sys.path.insert(1,os.path.join(B,'deep'))
sys.stdout.reconfigure(encoding='utf8')
import geno_g as g, json
import smrpg_events as E, smrpg_static as S
from paths import ROMS
from wm import D,homes,call
from absfind import r as rom
R=S.Rom(ROMS['JP']); N=json.load(open('names.json')); LN=N['LevelNames']; WN=N['WorldMapNames']
def ops(ev):
    return [(o['off'],bytes.fromhex(o['raw']),o) for o in D[ev]]
