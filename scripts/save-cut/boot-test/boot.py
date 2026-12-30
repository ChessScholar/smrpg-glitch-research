# Boots half-written save files in memory only (libretro core; nothing is ever written to a .srm).
import sys,os,glob,subprocess,pickle
from lab import *
def sram(m,slot=0):
    b=bytearray(b'\xff'*0x2000); b[slot*0x800:slot*0x800+0x7FE]=m[:0x7FE]; b[0x7FE]=slot; b[0x7FF]=0; b[0xFFE]=0; return bytes(b)
def boot(t,m):
    e=emu(t); b=sram(m); L=e.bwram
    for i in range(len(L)): L[i]=0
    ok=boot_checkpoint(e,b); return e,ok
def rep(e,ok): return 'control %s slot0 byte %02X | party n%d %s | room %d pos %s | $7062.2=%d $706E.4=%d $7083.6=%d $7043.0=%d coins %d | %s'%(ok,e.bwram[0],e.iram[0x32],list(e.iram[0x33:0x38]),e.room(),e.pos(),e.flag(0x7062,2),e.flag(0x706E,4),e.flag(0x7083,6),e.flag(0x7043,0),e.u16(e.wram,S+0xAF),'frame %d'%e.frame)
if __name__=='__main__':
    for t in sys.argv[1].split(','):
        for f in sorted(glob.glob(os.path.join(BASE,'mixed','*_%s_*.srm'%t))):
            m=open(f,'rb').read()[:0x800]; k=os.path.basename(f)[0]
            e,ok=boot(t,m); print(t,k,rep(e,ok),flush=True)
            if ok: pickle.dump(e.save(),open(os.path.join(OUT,'%s_%s.st'%(t,k)),'wb')); shot(e,os.path.join(OUT,'%s_%s.png'%(t,k)))
        bad=bytearray(m); bad[0x20]^=1; e,ok=boot(t,bytes(bad)); print(t,'control, one bit wrong:',rep(e,ok),flush=True)
