# run the animation walker (smrpg-hunt-bd) on JP and list item/coin/key commands and memory commands with bank 7F or 7E:E0xx targets
import sys,os,pickle
here=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(here,'../../smrpg-hunt-bd/scripts'); sys.path.insert(0,W); os.chdir(W)
import walkbd
P=os.path.join(here,'fightout_walk.pk')
if not os.path.exists(P):
    r=walkbd.run('JP'); pickle.dump({'cov':r['cov'],'seen':r['seen'],'bad':r['bad'],'len':{o:r['oplen'](o) for o,v in r['cov'].items() if v=='c'}},open(P,'wb'))
D=pickle.load(open(P,'rb')); cov=D['cov']; L=D['len']; seen=D['seen']
b=open(walkbd.ROMS['JP'],'rb').read()
def src(o):
    while o not in seen and o>0: o-=1
    return seen.get(o,'?')
if __name__=='__main__':
    for op in (0xBB,0xBC,0xBD,0xBE,0xBF,0xC0): 
        h=[o for o in L if b[o]==op]; print('%02X'%op,len(h)); 
        for o in sorted(h): print('   %06X %s | %s'%(o,b[o:o+L[o]].hex(' '),src(o)[:110]))
