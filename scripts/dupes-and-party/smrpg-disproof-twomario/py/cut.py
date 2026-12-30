from legs import *
BIG=2000000000
def hook(e):
    h=Hook(e); cpu=h.findcpu(); assert len(cpu)==1,cpu; h.install(cpu[0][0],[t for t in h.tabs if t[1]==1536]); h.a,h.b2=h.cnt; h.a.value=h.b2.value=BIG
    h.cyc=C.c_int32.from_address(h.b+h.cpu+4); e.h=h
def tm(e,fr):   # ms since the frame start at which the pad was read
    v=e.h.vc(); l=(v-225)%262; return fr*16.639+(l*1364+e.h.cyc.value)/21477.27
def e_left(e): return e.left<=0
def stopat(e,N):          # A goes down, the second frame stops after N main-processor instructions
    e.step('A',1); e.h.a.value=N; e.step('A',1); e.left=e.h.a.value; e.h.a.value=BIG; e.h.b2.value=BIG; g=e.log[0]; e.log=(g,'CUT A',N); x=tm(e,1); return x if e_left(e) else x+16.639
def find(e,t):            # N for a wanted time, tried from a save state
    s=e.save(); lo,hi=200,16000
    for i in range(16):
        m=(lo+hi)//2; e.load(s); x=stopat(e,m)
        if x<t: lo=m
        else: hi=m
        if hi-lo<=1: break
    e.load(s); return hi
def cuttry(e,t,dst=1,src=2):
    e.loadf(src,True); e.quick(); e.move(0,dst); e.r('A',2,30+e.j(0,5)); e.r('U',2,20+e.j(0,5)); O=e.slot(dst); N=find(e,t); x=stopat(e,N); e.reset(); M=e.slot(dst); e.files(); A=e.slot(dst)
    return x,N,O,M,A
def spot(M,O,S):          # how far the copy got, from the bytes that differ between the two saves
    d=[i for i in range(0x7FC) if O[i]!=S[i]]; n=[i for i in d if M[i]==S[i]]; return (max(n) if n else -1),min([i for i in d if M[i]!=S[i]] or [0x7FF])
