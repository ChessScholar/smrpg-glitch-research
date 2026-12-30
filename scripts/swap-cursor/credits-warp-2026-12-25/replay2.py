# plays a recorded input list on a fresh emulator from the card. mode: all | nowarp (last confirm A left out) | notable (both table swaps left out)
from nav import *
ID,mode=sys.argv[1],sys.argv[2]; T=time.time(); LOG,MARK=pickle.load(open(os.path.join(OUT,'full2_%s.pkl'%ID),'rb')); e=emu('JP'); e.load(pickle.load(open(os.path.join(OUT,'card_JP.st'),'rb')))
skip={'all':[],'nowarp':['warp'],'notable':['t1','t2']}[mode]; skip={MARK[k] for k in skip}; A=0x3089
FILL=sys.argv[3] if len(sys.argv)>3 else ''
if FILL:
    for a in pickle.load(open(os.path.join(OUT,'unset.pkl'),'rb')): e.bwram[a]=int(FILL,16)
for i,(b,n) in enumerate(LOG): e.step('' if i in skip else b,n)
w='%02X%02X'%(e.bwram[A+1],e.bwram[A]); log=[]; n=0
while n<5200:
    e.step('',10); n+=10; s=('%03X'%e.room(),'%02X'%e.wram[0xB])
    if not log or log[-1][1:]!=s: log.append((n,)+s)
print(ID,mode,'fill',FILL or '-','word',w,log,round(time.time()-T),'s'); shot(e,os.path.join(OUT,'replay2_%s_%s%s.png'%(ID,mode,FILL)))
