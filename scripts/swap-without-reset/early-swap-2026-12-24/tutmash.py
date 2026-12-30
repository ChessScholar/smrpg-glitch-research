# FORCED: ROM copy where X opens the pause menu in tutorial mode n (patch at C3:156D). Random buttons; does the main cursor leave the list, or land on entry 7 (swap)?
import sys, os, random, time, paths
t,n,sv=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
r=bytearray(open(paths.ROMS[t],'rb').read()); assert r[0x3156D:0x31572].hex()=='e2209caa09' and r[0x31568]==0x20
z=max(range(0x3D000,0x3FF00,16),key=lambda a:next((k for k in range(256) if r[a+k]),256)); assert not any(r[z:z+32])
r[z:z+9]=bytes([0xE2,0x20,0xA9,n,0x85,0x59,0x4C,0x68,0x15]); r[0x3156D:0x31570]=bytes([0x4C,z&255,z>>8&255])
f=os.path.join(paths.OUT,'tut_%s_%d_%d.smc'%(t,n,sv)); open(f,'wb').write(r); paths.ROMS=dict(paths.ROMS); paths.ROMS[t]=f
import lab; lab.ROMS=paths.ROMS
e=lab.emu(t); st=lab.state(t,sv); T=time.time(); bad=[]; opens=0; tutf=0; fr=0; swap=0; ends=set()
for seed in range(40):
    if time.time()-T>42: break
    random.seed(seed); e.load(st); e.step('X',2); e.step('',40); opened=0
    for _ in range(450):
        b=random.choice('AAABBUDLRXYS'); k=random.randint(1,3); g=random.randint(0,12); e.step(b,k); e.step('',g); fr+=k+g
        w=e.wram
        if w[0xB]!=0xC3:
            if opened: ends.add('closed to field'); break
            continue
        opened=1; tutf+=w[0x9AA]!=0; c,m=w[0x928],w[0x91B]
        if not w[0x9AA]: ends.add('tutorial flag off while menu open')
        if m and c>=m: bad.append((seed,c,m))
        if c<9 and w[0x91C+c]==7: swap+=1
    opens+=opened
print(t,'tutorial',n,'save',sv,'runs opened',opens,'frames',fr,'samples in tutorial',tutf,'cursor past list',bad[:5],len(bad),'on swap entry',swap,'ends',ends)
