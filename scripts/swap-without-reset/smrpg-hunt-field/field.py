"""field.py STATE SEED SECONDS [--strong] [--bot mix|wild|normal] : random normal play (walking, jumping, talking, menus, fights) on JP 1.0 with alarms for near misses.
Keeps a save state for each new situation (room, place, running scripts) and goes on from the least-tried ones. A hit is written with its full button list from the start state.
--strong: party stats raised in memory first (FORCED start), so fights end fast. A hit must then be repeated from the plain save."""
import sys, os, json, time, random, zlib, argparse, pickle
F=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'smrpg-glitch-fuzzer','scripts'); sys.path.insert(0,F); sys.dont_write_bytecode=True
from lab import *; from bot import *; from checks import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(HERE),'out')
T=pickle.load(open(os.path.join(HERE,'tables.pk'),'rb')); R=T['R']; GA=T['GA']; WE=T['W']
LO,HI=0x3040,0x3100                                     # saved story bits and byte counters $7040-$70FF
NATIVE={(a,b) for a in (0x7040,0x7041,0x7042,0x7043,0x7044,0x70DE,0x70DF,0x70AC,0x70AD,0x70AE,0x70AF,0x70A8) for b in range(8)}   # changed by the engine itself: fight result, room change, world map, touched object
class FieldWatch(Watch):
    def reset(s):
        super().reset(); e=s.e; s.fl=C.string_at(ptr(e.bwram,LO),HI-LO); s.can=C.string_at(ptr(e.bwram,0x2EC6),0x8A); s.rooms=[e.room()]; s.over=None; s.evs=[]; s.size=e.iram[0x32]; s.sw=e.bwram[0x3062]&4; s.dead=False; s.oth=0; s.calm=0
    def keep(s): return (s.fl,s.can,list(s.rooms),list(s.evs),s.size)
    def put(s,k): s.fl,s.can,s.rooms,s.evs,s.size=k[0],k[1],list(k[2]),list(k[3]),k[4]
    def isload(s,now): return any(C.string_at(ptr(s.e.bwram,n*0x800+0x3F0+0x45),0x50)==now[5:0x55] for n in range(4))      # story bits now equal a save slot: Continue after a Game Over
    def step(s):
        n0=len(s.hits); super().step(); e=s.e
        if e.iram[0x16C]&1: s.hits[n0:]=[x for x in s.hits[n0:] if not x[0].startswith('menu-')]      # a script is running: this is a shop, not the pause menu
        b=e.bwram; r=e.room(); mb=e.wram[0xB]
        s.oth=0 if mb in (0xC0,0xC2,0xC3) else s.oth+1
        if s.oth>900: s.dead=True                        # title screen or intro
        if r!=s.rooms[-1]: s.rooms=(s.rooms+[r])[-3:]
        th=e.iram[0x16C]; ev=e.u16(e.iram,0x16E)&0xFFF
        if th&1 and (not s.evs or ev!=s.evs[-1]): s.evs=(s.evs+[ev])[-4:]
        s.over=(r,th&7,ev) if bin(th&7).count('1')>1 else None
        s.calm=s.calm+1 if mb in (0xC0,0xC3) and not e.in_battle() else 0      # during a fight the story bits are parked in 7F and this memory is scratch
        if s.calm<20: return s.hits
        now=C.string_at(ptr(b,LO),HI-LO)
        if now!=s.fl:
            old,s.fl=s.fl,now
            if not s.isload(now) and mb in (0xC0,0xC2,0xC3):
                ok=lambda q: q in GA or q in NATIVE or any(q in R[x]['bits'] for x in s.rooms if x in R) or any(q in WE.get(i,()) for i in s.evs) or any(q in WE.get(i,()) for i in MAPEV)
                for i,(x,y) in enumerate(zip(old,now)):
                    if x!=y and i<0x60:      # $70A0 and up are byte counters, not story bits
                        bad=[k for k in range(8) if (x^y)>>k&1 and not ok((0x7040+i,k))]
                        if bad: s.hit('story-bit','$%04X %02X->%02X, bits %s not written by any script of rooms %s, event %d, threads %02X, menu %02X'%(0x7040+i,x,y,bad,s.rooms,ev,th,mb))
            elif s.isload(now): s.size=e.iram[0x32]
        for k in range(4):
            v=b[0x30A8+k]
            if 0x30<=v<0xF0: s.hit('object-number','$%04X = %02X in room %d, event %d'%(0x70A8+k,v,r,ev))
        if b[0x3062]&4 and not s.sw: s.hit('SWAP','Swap flag on in room %d, event %d, party %s'%(r,ev,list(e.iram[0x33:0x38])))
        n=e.iram[0x32]
        if n!=s.size and mb==0xC0 and s.quiet>30:
            if n>s.size and not any(R[x]['join'] for x in s.rooms if x in R): s.hit('party-gain','size %d -> %d in room %d, event %d'%(s.size,n,r,ev))
            s.size=n
        if th&1 and ev<4096 and s.rc>5 and s.quiet>30 and mb==0xC0 and r in R:
            s.persist('foreign-event',ev not in R[r]['ev'] and all(ev not in R[x]['ev'] for x in s.rooms if x in R) and ev not in MAPEV,lambda:'event %d runs in room %d, not one of its events'%(ev,r),6)
        if mb==0xC0 and s.quiet>5 and e.iram[0x109]>8: s.hit('record-list','%d saved movement records in room %d, event %d'%(e.iram[0x109],r,ev))
        if s.f%60==0:
            c=C.string_at(ptr(b,0x2EC6),0x8A); c=c[:6]+s.can[6:6+56]+c[62:]      # 40:2ECC on = saved movement scripts, 7 bytes each, count at $3109: 8 are normal
            if c!=s.can: i=[k for k in range(0x8A) if c[k]!=s.can[k]]; s.hit('spare-memory','40:%04X %02X->%02X, %d bytes'%(0x2EC6+i[0],s.can[i[0]],c[i[0]],len(i))); s.can=c
        return s.hits
def fcell(e,w):
    if w.mode=='battle': return ('b',)
    if w.mode=='menu': return ('m',e.room())
    x,y,z=e.pos(); th=e.iram[0x16C]
    return ('f',e.room(),x//32,y//32,z//16,th&0x7F,(e.u16(e.iram,0x16E)&0xFFF) if th&7 else 0,e.iram[0x176])
class Mix:
    """Half person-like play, half odd: menus on odd frames, taps during scripts, and pushes against whatever is near."""
    def __init__(s,seed): s.a=NormalBot(seed); s.b=WildFuzz(seed+1); s.r=random.Random(seed+2)
    def next(s,e,mode):
        r=s.r; th=e.iram[0x16C]&15
        if mode=='battle' or mode=='menu': return s.a.next(e,mode)
        if th and r.random()<.5: return [(r.choice(('U','D','L','R','UL','UR','DL','DR'))+r.choice(('','Y','B','A','X','YB')),r.randint(1,16)),('',r.randint(0,6))]      # a script is running: move and press on
        if th and r.random()<.5: return [('A',3),('',r.randint(4,20))]
        return (s.a if r.random()<.6 else s.b).next(e,mode)
def strong(e):
    for c in range(5):
        o=S+20*c; w=e.wram; w[o+1]=w[o+3]=0xE7; w[o+2]=w[o+4]=3; w[o+5]=90
        for k in (6,7,8,9): w[o+k]=250
MAPEV=T['mapev']|{16,17,18,19,20}      # 16-20: an enemy touched Mario, start the fight
HARD_SKIP=('soft','stuck','level-range','hp-range','menu-stats')
if __name__=='__main__':
    A=argparse.ArgumentParser(); [A.add_argument(x) for x in ('state','seed','seconds')]; A.add_argument('--strong',action='store_true'); A.add_argument('--bot',default='mix'); A.add_argument('--cap',type=int,default=6000); A.add_argument('--out',default=''); A.add_argument('--plant',default=''); a=A.parse_args(); OUT=os.path.join(OUT,a.out)
    st0=int(a.state) if a.state.isdigit() else a.state; name=os.path.basename(str(a.state)).split('.')[0]; tag='%s_s%s%s'%(name,a.seed,'_strong' if a.strong else '')
    e=emu('JP'); e.load(pickle.load(open(st0,'rb')) if str(st0).endswith('.st') else state('JP',st0)); 
    if a.plant:      # test only: FILEOFFSET:HEX written over a script in emulator ROM
        o,h=a.plant.split(':'); Rm=(C.c_ubyte*0x400000).from_address(C.addressof(e.iram)+0x5000)
        for i,v in enumerate(bytes.fromhex(h)): Rm[int(o,16)+i]=v
    if a.strong: strong(e)
    w=FieldWatch(e); r=random.Random(int(a.seed)); bot=Mix(int(a.seed)) if a.bot=='mix' else BOTS[a.bot](int(a.seed)); K=('prev','menu','mode','quiet','room','rn','rc')
    pack=lambda:(zlib.compress(e.save()[0],1),[getattr(w,x) for x in K],w.keep())
    def back(p):
        e.load((zlib.decompress(p[0]),0)); w.reset(); [setattr(w,x,v) for x,v in zip(K,p[1])]; w.put(p[2])
    t0=time.time(); fr=0; tries=0; root=pack(); arc={fcell(e,w):[root,[],0]}; rooms={e.room():list(arc)}; tried={}; seen={}; over={}; dead=0; tlog=t0
    LOG=open(os.path.join(OUT,tag+'.log'),'a'); say=lambda *x:(print(*x,file=LOG,flush=True))
    while time.time()-t0<float(a.seconds):
        g=min(r.sample(list(rooms),min(4,len(rooms))),key=lambda q:tried.get(q,0)/(1+len(rooms[q])**.5)); tried[g]=tried.get(g,0)+1
        ks=r.sample(rooms[g],min(10,len(rooms[g]))); k=min(ks,key=lambda c:arc[c][2]); c=arc[k]; c[2]+=1; tries+=1
        back(c[0]); base=c[1]; log=[]; left=r.randint(3,9); bt=0; nh=0
        while left>0:
            left-=1; stop=False
            for b,n in bot.next(e,w.mode):
                if n<=0: continue
                log.append((b,n))
                for j in range(n):
                    e.step(b); w.step(); fr+=1
                    if w.over and w.over not in over:
                        over[w.over]=1; say('OVERLAP',w.over,'sec',round(time.time()-t0)); json.dump(dict(state=name,strong=a.strong,over=w.over,log=base+log[:-1]+[(b,j+1)]),open(os.path.join(OUT,'over_%s_%d_%d_%d.json'%((tag,)+w.over)),'w'))
                if w.dead: stop=True; break
            if len(w.hits)>nh:
                for h in w.hits[nh:]:
                    if h[0].startswith(HARD_SKIP): continue
                    if a.strong and h[0].startswith('battle-hp') and int(h[1].split()[-1].split('/')[0])<=int(h[1].split('/')[-1]): continue      # raised party: a level-up takes max HP past 999
                    key=(h[0],h[1][:26]); seen[key]=seen.get(key,0)+1
                    if seen[key]==1:
                        fn='hit_%s_%d.json'%(tag,len(seen)); json.dump(dict(state=name,strong=a.strong,hit=h,log=base+log),open(os.path.join(OUT,fn),'w')); say('HIT',h,'sec',round(time.time()-t0),fn)
                nh=len(w.hits)
            if stop: dead+=1; break
            if w.mode=='battle': bt+=1; left+=1 if bt<140 else 0; continue
            q=fcell(e,w)
            if q[0]=='f' and w.oth==0 and q not in arc and len(arc)<a.cap and q[1]<510:
                left+=2; arc[q]=[pack(),base+log,0]; rooms.setdefault(q[1],[]).append(q); say('ROOM',q[1],'sec',round(time.time()-t0),'frames',fr) if len(rooms[q[1]])==1 else None
        if time.time()-tlog>300: tlog=time.time(); say('AT sec %d frames %d tries %d cells %d rooms %d overlaps %d hits %s dead %d'%(tlog-t0,fr,tries,len(arc),len(rooms),len(over),dict(seen),dead))
    say('END sec %d frames %d tries %d cells %d rooms %s overlaps %s hits %s dead %d'%(time.time()-t0,fr,tries,len(arc),{q:len(v) for q,v in sorted(rooms.items())},sorted(over),{str(k):v for k,v in seen.items()},dead))
