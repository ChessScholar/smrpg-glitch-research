# FORCED (moves, HP, FP edited in the main pause menu, Equip already opened and closed so 7E:2A06 = 0). Peach casts her 7th move.
import subprocess,sys,time; from lab import *
T0=time.time(); tag=sys.argv[1]; e=emu(tag); w=e.wram; near='%s/%s_052nearA.st'%(STATES,tag)
SP='Jump,FireOrb,SuperJump,SuperFlame,UltraJump,UltraFlame,Therapy,GroupHug,SleepyTime,ComeBack,Mute,PsychBomb,Terrorize,PoisonGas,Crusher,BowserCrush,GenoBeam,GenoBoost,GenoWhirl,GenoBlast,GenoFlash,Thunderbolt,HPRain,Psychopath,Shocker,Snowy,StarRain'.split(',')
hp=lambda k:(w[S+k*20+1]|w[S+k*20+2]<<8, w[S+k*20+3]|w[S+k*20+4]<<8)
def sethp(k,v): w[S+k*20+1]=v&255; w[S+k*20+2]=v>>8
def snap(): return dict(S=bytes(w[S:S+0x400]),party=bytes(e.iram[0x32:0x38]),flags=bytes(e.bwram[0x3040:0x30A0]))
def diff(a,b): return {k:['%03X:%02X>%02X'%(i,x,y) for i,(x,y) in enumerate(zip(a[k],b[k])) if x!=y] for k in a if a[k]!=b[k]}
def open_list(ids=None,hps={},fp=99):            # -> Peach's move list, cursor on the 7th move
    e.load(state(tag,near)); w[S+0xB1]=w[S+0xB2]=fp
    if ids:
        v=sum(1<<i for i in ids)
        for i in range(4): w[S+20+16+i]=v>>(8*i)&255
    for k,v in hps.items(): sethp(k,v)
    for b,c in (('U',20),('A',90),('D',20),('D',20),('A',60),('U',20)): press(e,b,2,c)
def leave():
    for _ in range(8):
        if w[0xB]==0xC0: break
        press(e,'B',2,60)
    e.step('',60); return w[0xB]==0xC0
SPOT=(0xFA80,0xFB00,0xFB80)                      # menu copy of party spots 1-3; HP word at +11, max HP at +13
chp=lambda i: w[SPOT[i]+0x11]|w[SPOT[i]+0x12]<<8
def setc(i,v): w[SPOT[i]+0x11]=v&255; w[SPOT[i]+0x12]=v>>8
def cast(ids=None,up=0,hps=(60,60,60),fp=99,n=1): # returns changes in the save block etc. after the menu is closed, against the same visit without the cast
    open_list(ids,{},fp); 
    for i,v in enumerate(hps): setc(i,v)
    sp=w[0x2940+w[0x92A]]; press(e,'A',2,60)
    for _ in range(up): press(e,'U',2,20)
    st=e.save(); c0=bytes(w[0xFA00:0xFC00]); 
    for _ in range(6): press(e,'B',2,60) if w[0xB]!=0xC0 else None
    e.step('',60); base=snap(); e.load(st)
    for _ in range(n): press(e,'A',2,90)
    h=[chp(i) for i in range(3)]; f=w[0xFA0C]; ch=['%04X:%02X>%02X'%(0xFA00+i,x,y) for i,(x,y) in enumerate(zip(c0,bytes(w[0xFA00:0xFC00]))) if x!=y]
    out=leave(); return sp,h,ch,out,diff(base,snap())
