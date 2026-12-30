# decoder for the 256 monster scripts (pointer table F9:30AA, two parts split by FF), lengths C2:B234
import sys
sys.path.insert(0,'../scripts')
from da import r
w=lambda a:r[a]|r[a+1]<<8
T=0x390000|w(0x390010)
LEN=list(r[0x2B234:0x2B254])
def dec(i):
    p=0x390000|w(T+2*i); out=[]; part=0
    while part<2:
        c=r[p]
        if c<0xE0: out.append((p,part,bytes([c]))); p+=1; continue
        n=LEN[c-0xE0]
        out.append((p,part,bytes(r[p:p+n]))); p+=n
        if c==0xFF: part+=1
        if len(out)>400: break
    return out
NM={0xE0:'attack one of',0xE2:'target',0xE3:'message',0xE5:'BATTLE EVENT',0xE6:'inc/dec 7EE0',0xE7:'set/clr bits 7EE0',0xE8:'clear 7EE0',0xEA:'remove/call',0xEB:'invuln',0xEC:'EXIT BATTLE',0xED:'random->E005',0xEF:'spell',0xF0:'one spell of',0xF1:'anim',0xF2:'targetable',0xF3:'disable cmd',0xF4:'items',0xFB:'nothing',0xFC:'IF',0xFD:'wait',0xFE:'wait/restart',0xFF:'--end'}
COND={0:'obj z=0?',1:'attacked by cmd',2:'attacked by spell',3:'attacked by item',4:'element',5:'attacked',6:'target HP<',7:'HP <',8:'target status',9:'not status',0xA:'phase(E006)=',0xB:'7EE0 <',0xC:'7EE0 >=',0xD:'target alive/dead',0xE:'bits set',0xF:'bits clr',0x10:'formation / last alive',0x11:'only one alive',0x12:'x',0x13:'x'}
def show(i):
    for p,part,b in dec(i):
        c=b[0]; s=NM.get(c,'attack %02X'%c if c<0xE0 else '?')
        if c==0xFC: s+=' '+COND.get(b[1],'?')
        print('  %06X %d %-14s %s'%(0xC00000+p,part,b.hex(' '),s))
if __name__=='__main__':
    for a in sys.argv[1:]: print('monster',a); show(int(a))
