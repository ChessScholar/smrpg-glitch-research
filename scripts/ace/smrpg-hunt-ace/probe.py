import sys, io, contextlib, time, pickle, json
sys.path.insert(0,'.'); sys.path.append('../../smrpg-hunt-swapleft/scripts')
from nav import *
from lab import state, shot, info
from loadlab import new
from paths import OUT
import rx
NEED=[(203,0x38,0x1B0A),(203,0x3A,0x1B0B),(207,0x42,0x1B07),(235,0x3C,0x1C10),(212,0x48,0x1B0F),(212,0x76,0x1B0C),(212,0x7C,0x1B0D),(212,0x7E,0x1B0E)]
L=json.load(open('names.json'))['LevelNames']
def words(e):
    w=e.wram
    return ' '.join('%d+%02X=%04X%s'%(s,k,w[0xFA80+0x80*s+k]|w[0xFA81+0x80*s+k]<<8,'*' if (w[0xFA80+0x80*s+k]|w[0xFA81+0x80*s+k]<<8)==v else '') for s,k,v in NEED)
e=new('mk')
def menuwords(e):
    sv=e.save(); e.step('X',3); e.step('',90); m=e.wram[0xB]; out=words(e); e.load(sv); return m,out
if __name__=='__main__':
    e.load(state('JP',15)); print('start room %03X mode %02X party'%(e.room(),e.wram[0xB]), bytes(e.iram[0x32:0x38]).hex(), 'ctl', controllable(e), 'pos', e.pos())
    shot(e,OUT+'/p_start.png')
    print(menuwords(e))
