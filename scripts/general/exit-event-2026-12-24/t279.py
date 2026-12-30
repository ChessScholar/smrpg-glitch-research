from lab import *
from smrpg_static import Rom
R=Rom(ROMS['JP'],'names.json')
def go(e,src,dst):
    p=[x for x in R.exits(src) if x['dest']==dst and x['type']==0][0]['off']&0xFFFF
    e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',300)
def st(e): return 'L%d %s D2 %02X %02X CE %02X cell %d thr%02X pend%d ex%d'%(e.room(),e.pos(),e.iram[0xD2],e.iram[0xD3],e.iram[0xCE],e.iram[0x48]|e.iram[0x49]<<8,e.iram[0x16C],e.iram[0x174],e.iram[0x115])
if __name__=='__main__':
    e=emu('JP'); e.load(state('JP',21)); go(e,281,279); print(st(e)); print('b4',e.flag(0x7056,4),'bb',e.flag(0x7057,3)); shot(e,OUT+'/l279.png')
    s=e.save()
    for k in 'YL','YR','YU','YD','YLU','YLD','YRU','YRD':
        e.load(s); r=[]
        for f in range(60):
            e.step(k,1)
            if e.iram[0x174] or e.iram[0x115] or e.iram[0x16C]&15 or e.room()!=279: r=st(e); break
        print(k,f,r or st(e))
