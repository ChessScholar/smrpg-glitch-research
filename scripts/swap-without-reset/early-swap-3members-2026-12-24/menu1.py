# X pressed around the frame a trigger fires. mode a: L232 ev2448. mode b: L230 ev2433 (warp). args: tag mode
import sys,pickle,os,collections
from lab import *
import smrpg_static as S, smrpg_events as E
t,mode=sys.argv[1:3]; e=emu(t); ev=lambda: e.iram[0x16C]&15
if mode=='a':
    e.load(pickle.load(open(os.path.join(OUT,t+'_L232.st'),'rb'))); e.step('',60)
else:
    R=S.Rom(ROMS[t]); e.load(state(t,10))
    q=[f for f in R.fields(227)[2] if any(o['op']==0x68 and int(o['raw'][2:4],16)==230 for o in E.decode_event(R,f['event'])[2])][0]
    e.setpos(q['x']*32+16*(q['y']&1),q['y']*8,q['z']*16)
    for k in range(300):
        e.step('',1)
        if e.room()==230: break
    e.step('',200); e.bwram[0x3045]=0x10; e.bwram[0x3046]=0; e.setpos(112,368,0); e.step('',5)
s=e.save(); res=collections.defaultdict(list); n=0
def sig(): return (e.room(),e.pos(),ev(),e.u16(e.iram,0x16E),e.iram[0x176],e.wram[0xB]==0xC3,e.flag(0x7083,6))
for run in ('YU','U'):
    e.load(s); F=None
    for k in range(120):
        e.step(run,1)
        if ev(): F=k+1; break
    print(t,mode,run,'trigger fires at frame',F,'event',e.u16(e.iram,0x16E),flush=True)
    for d in range(-14,F+3):                       # X goes down on frame d of the run (negative: before moving)
        for hold in (60,120,200):
            e.load(s); n+=1; opened=False; fired=None
            for k in range(min(d,0),max(d,0)+45):
                b=(run if k>=0 else '')+('X' if d<=k<d+2 else ''); e.step(b,1)
                if ev() and fired is None: fired=k+1
                if e.wram[0xB]==0xC3: opened=True
            e.step('',hold); opened|=e.wram[0xB]==0xC3
            if e.wram[0xB]==0xC3: e.step('B',2)
            e.step('',160); res[(opened,sig())].append((run,d,hold,'fired' if fired else 'not yet'))
print(t,mode,'runs',n,'different outcomes',len(res))
for (o,g),v in sorted(res.items(),key=lambda x:-len(x[1])):
    print('  menu opened' if o else '  no menu','room %d pos %s ev %d event %d 3176=%d inmenu %s bowyer %d'%g,'x%d'%len(v),v[0],v[-1])
pickle.dump(dict(res),open(os.path.join(OUT,'menu1_%s_%s.pkl'%(t,mode)),'wb'))
