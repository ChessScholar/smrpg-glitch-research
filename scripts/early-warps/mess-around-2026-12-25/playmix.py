"""playmix.py w seconds seed : random play in random mixed files. Logs any frame where the Swap bit turns on without Bowser, the party list changes oddly, or the game stops answering."""
import sys, pickle, os, time, random
from loadlab import *
w=int(sys.argv[1]); T=float(sys.argv[2]); random.seed(int(sys.argv[3])*1000+w)
e=new('pm%d'%w); st=pickle.load(open(FS,'rb')); out=open(os.path.join(OUT,'load','playmix%d_%s.txt'%(w,sys.argv[3])),'w')
FLT=len(sys.argv)>4
CUTS=[0x0CF,0x140,0x200,0x300,0x3C0,0x3C0,0x3C8,0x3D8,0x3F0,0x442,0x473,0x4F0,0x69C]
t0=time.time(); n=0; frames=0; stats={}
def party(): s=e.iram[0x32]; return s,bytes(e.iram[0x33:0x33+min(s,12)])
while time.time()-t0<T:
    a,b=random.randrange(55),random.randrange(55); k0=random.choice(CUTS)
    if a==b or (FLT and (srm(a) if k0>0x452 else srm(b))[0x452]&4): continue
    k=k0; d=bytearray(srm(a)[:k]+srm(b)[k:]); fix(d)
    f=go(e,d,st,600); n+=1; tag='new %03d old %03d cut %03X'%(a,b,k)
    if f is None: stats['no control']=stats.get('no control',0)+1; out.write('%s NOCONTROL room %03X\n'%(tag,e.room())); continue
    s0=e.bwram[0x3062]&4; p0=party(); rm0=e.room(); last=p0; log=[]; dead=0
    for i in range(80):
        r=random.random()
        if r<.45: btn=random.choice(['U','D','L','R','UL','UR','DL','DR']); m=random.randint(8,60)
        elif r<.65: btn='B'+random.choice(['','U','D','L','R']); m=random.randint(2,20)
        elif r<.85: btn='A'; m=2
        elif r<.92: btn='X'; m=2
        else: btn=random.choice(['Y','S','B','D']); m=2
        for j in range(m+random.randint(0,12)):
            e.step(btn if j<m else '',1); frames+=1
            s=e.bwram[0x3062]&4
            if s and not s0:
                P=party(); log.append('SWAPBIT frame %d room %03X party %s bowser %s'%(frames,e.room(),P[1].hex(),2 in P[1])); s0=4
                if 2 not in P[1]: lab.shot(e,os.path.join(OUT,'load','swapbit_%03d_%03d_%03X.png'%(a,b,k)))
            P=party()
            if P!=last:
                log.append('PARTY %d:%s -> %d:%s room %03X'%(last[0],last[1].hex(),P[0],P[1].hex(),e.room())); last=P
    bk=e.wram[0xB]
    if bk not in (0xC0,0xC3,0xC2): log.append('BANK %02X room %03X'%(bk,e.room()))
    out.write('%s room %03X->%03X ctrl %d bank %02X %s\n'%(tag,rm0,e.room(),f,bk,' | '.join(log))); out.flush()
out.write('done %d mixes %d frames %.0fs %s\n'%(n,frames,time.time()-t0,stats))
