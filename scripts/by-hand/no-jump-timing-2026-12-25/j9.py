"""Melody Bay: from which spots does Up+B reach the block, and where does Mario end up when a direction is simply held? + height by press frame after a load"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
src=open('j4.py').read().replace("WHO,SD=sys.argv[1],int(sys.argv[2])",""); WHO,SD='N',1; exec(src[src.index('from cam3h'):src.index('C={}')].replace("'../../smrpg-hunt-byhand/out/pad_%s.st'","'../out/tpn_%s.st'").replace("e.room()==16","e.room()==74"))
ri=random.randint
if PART==0:
    import pickle; K=pickle.load(open('../out/j8_N4.pkl','rb')); d=[k for k in K if fc(k[3])[1]==140][0][2]
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',180); s=e.save(); out=[]
    for n in range(200,250):
        e.load(s); e.step('U',n-180); e.step('UB',5); ok=False
        for f in range(75):
            e.step('U')
            if e.wram[0xB]==0xC3: ok=True; break
        out.append('%d:%02X'%(n,z()&0xFF) if ok else '--')
    print('press frame -> height',' '.join(out)); 
else:
    for h in ('R','D','DR','UR'):
        C=Counter(); t1=time.time()
        while time.time()-t1<9:
            e.load(s); to(ri(585,650),ri(250,290),120); a=e.pos(); 
            if e.room()!=74 or e.wram[0xB]!=0xC0: continue
            e.step(h,120); b=e.pos(); e.step('',5)
            if e.wram[0xB]!=0xC0: C['menu/other']+=1; continue
            ok=hop('U',ri(3,10)); C[(b[:2],'hit' if ok else 'miss')]+=1
        print(h,C.most_common(8))
