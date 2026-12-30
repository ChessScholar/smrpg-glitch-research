# live check: in many fights, watch the script variables' target: record every change in 7F outside F800-F8FF and 0-4FFF, frame by frame, with specials and items used (Y / X menus)
from lab import *
import glob,random,sys,time
part=int(sys.argv[1]); T=time.time(); e=emu('JP'); fs=sorted(glob.glob(os.path.join(STATES,'JP_*b*_*.st'))); random.seed(part); random.shuffle(fs); n=0; hit=[]; used=0
for f in fs:
    if time.time()-T>45: break
    s=pickle.load(open(f,'rb')); s=s if not isinstance(s,dict) else s.get('state',s); e.load(s); e.step('',2)
    if e.wram[0xB]!=0xC2: continue
    used+=1; ref=bytes(e.wram[0x15000:0x176F0])
    for k in range(60):
        btn=random.choice([['Y','','A','','A'],['Y','R','A','','A'],['X','','A','','A'],['Y','D','A','','A'],['A','','A'],['Y','D','D','A','','A'],['B','B']])
        for b in btn: e.step(b,2); e.step('',12); n+=14
        if e.wram[0xB]!=0xC2: break
        c=bytes(e.wram[0x15000:0x176F0])
        if c!=ref:
            d=[i for i in range(len(c)) if c[i]!=ref[i]]; hit.append((os.path.basename(f),k,'%04X'%(0x5000+d[0]),len(d),e.wram[0xB])); break
print('part',part,'fights',used,'frames',n,'parked area changed:',hit[:6])
