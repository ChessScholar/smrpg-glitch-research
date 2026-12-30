from sl import *
import glob
C1=open('../../../smrpg-calculator/bz/img/hit_1.bin','rb').read()[:0x7FE]
P31=open(glob.glob('../../../saves/031*')[0],'rb').read()[:0x7FE]
if __name__=='__main__':
    e=new(None); boot(e,[C1,P31]); loadslot(e,0); e.step('',300); print(inf(e)); pickle.dump(e.save(),open('../st/o_in','wb'))
    pr(e,'X',2,110); pr(e,'A',2,110); png(e,'it0'); pr(e,'A',2,60); png(e,'it1'); pr(e,'R',2,30); png(e,'it2')
