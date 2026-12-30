from route import *
from m3 import walk
class Legs(Run):
    def goto(s,cells,ups=(8,16,24,40),tries=6,run=''):
        e=s.e; q=None
        for t in range(tries):
            for up in ups:
                if path(R_,e.room(),e.pos()[:2],cells,(),up): break
            else: s.say('no path',e.room(),e.pos(),cells); return 'no path'
            q=go(e,R_,cells,(),up,run)
            if 'stuck' not in q: return q
            e.step('',ri(20,60))
        return q
    def waitmap(s,n=600):
        for k in range(n):
            if s.onmap(): s.e.step('',100); return True
            s.e.step('')
        return False
    def tomap(s,cells):
        """walk to the map exit, then push out of it"""
        q=s.goto(cells); e=s.e
        if s.waitmap(200): return True
        for d in ('DL','D','L','DR','R','UL','U','UR'):
            b=e.save()
            for j in range(120):
                e.step(d)
                if e.wram[0xB]==0xC3 or e.iram[0x115]: break
            if s.waitmap(400): return True
            e.load(b)
        s.say('no map from',e.room(),e.pos(),q); return False
    def spot(s): return s.e.wram[0x9E5]
    def mapto(s,t,ds):
        for _ in range(12):
            if s.spot()==t: break
            s.e.step(ds[0],6); s.e.step('',200)
            if s.spot()!=t and len(ds)>1 and _%3==2: ds=ds[1:]+ds[:1]
        ok=s.spot()==t; s.e.step('A',3); s.e.step('',400); settle2(s.e); s.say(' map spot',t,ok,'-> room',s.e.room(),s.e.pos()); return ok
    def inn(s):
        """from the Moleville street into the inn room"""
        e=s.e; q=s.goto([(15,84)]); 
        for _ in range(300):
            if e.room()==INN: break
            e.step('')
        e.step('',150); 
        if e.room()!=INN: s.srch((496,672),INN)
        s.say(' inn',e.room(),e.pos(),q); return e.room()==INN
    def cross_pass(s):
        e=s.e; s.outside(); s.tomap([(12,92)]); s.mapto(25,['L']); q=s.goto([(19,25)],(40,),1,'Y'); s.say(' pass 1',q); 
        for _ in range(400):
            if e.room()==101: break
            e.step('')
        settle2(e); s.say(' pass 2',e.room(),e.pos()); av=[(f['x'],f['y']) for f in R_.fields(101)[2] if f['event']!=2334]; e.step('',ri(0,120)); go(e,R_,[(14,92)],av,40); ok=s.tomap([(14,91)]); s.say(' on the map',ok,'spot',s.spot(),'coins',s.coins()); return ok
    SHOP=[8,9,0xA,0x29,0x2C,0x2A,0x2B,0x61,0x64]
    gear=lambda s:list(s.e.wram[0x1F864:0x1F882]); items=lambda s:list(s.e.wram[0x1F882:0x1F8A0])
    def openshop(s):
        e=s.e; ok=s.srch((272,560),336)
        for t in range(150):
            x,y,z=e.pos(); e.step(('L' if x>435 else 'R' if x<429 else '')+('U' if y>131 else 'D' if y<125 else ''),2)
            if t%8==0:
                e.step('A',2); e.step('',4)
                if ev(e) or e.wram[0xB]!=0xC0: break
        for t in range(60):
            if e.wram[0xB]!=0xC0: break
            e.step('A',2); e.step('',20)
        e.step('',90); return e.wram[0xB]!=0xC0
    def trade(s,ops,pic=None):
        e=s.e; s.say(' shop open',s.openshop(),'coins',s.coins()); line=0
        for k,(o,i) in enumerate(ops):
            sec=0 if o=='buy' else 1 if i>=0x60 else 2
            while line<sec: s.P('D',20,2); line+=1
            while line>sec: s.P('U',20,2); line-=1
            s.P('A',60,2); lst=s.SHOP if sec==0 else [x for x in (s.items() if sec==1 else s.gear()) if x!=255]; n=lst.index(i)
            for _ in range(n): s.P('D',14,2)
            if pic: shot(e,'../out/%s_%d.png'%(pic,k+1))
            c=s.coins(); s.P('A',50,2)
            if s.coins()==c: s.P('A',50,2)
            s.say('  ',o,'%02X'%i,'line',sec+1,'row',n+1,'coins',c,'->',s.coins()); s.P('B',60,2)
        for _ in range(8):
            if e.wram[0xB]==0xC0: break
            s.P('B',90,2)
        settle2(e); e.step('',60); ok=s.srch((368,150),108); return ok
    def tower(s):
        """on the street or in the inn -> map -> Tower -> the whole scene -> back on the map"""
        e=s.e; s.outside(); s.tomap([(12,92)]); s.mapto(26,['L']); return s.scene()
    def scene(s):
        e=s.e; n0=e.iram[0x32]; q=s.goto([(7,110),(8,111),(7,111)]); 
        if ev(e): settle2(e); q=s.goto([(7,110),(8,111),(7,111)])
        for k in range(300):
            if ev(e) or e.room()!=202: break
            e.step(('UR' if k%60<40 else 'U') if k%30<20 else ('A' if k%30<23 else ''),1)
        if e.room()!=202: s.say(' the Tower door opened: scene already done'); return False
        settle2(e); s.goto([(5,113),(5,112),(4,113)],tries=1); 
        for k in range(9000):
            if e.iram[0x32]!=n0 and e.wram[0xB]==0xC0 and ev(e)==0 and e.iram[0x115]==0 and e.iram[0x180]==1: break
            m=e.wram[0xB]; e.step('B' if k%20<2 and m!=0xC0 else ('A' if k%16<2 and m==0xC0 else ''),1)
        s.say(' scene done after',k,'frames, party',s.party(),'swap',e.flag(0x7062,2),'room',e.room(),e.pos()); e.step('',60); return True
    def home(s,frm=None):
        s.tomap([(1,121)]); s.mapto(24,['R','L']); return s.e.room()==108
if __name__=='__main__':
    from mk import card
    from sv import load
    r=Legs(card([load(15)[1]]),int(sys.argv[1])); e=r.e; tag='A'+sys.argv[1]
    r.load(0); r.cross_pass(); shot(e,'../out/%s_map.png'%tag); r.mapto(24,['R','L']); r.inn(); print('corner',r.corner(),'hop',r.hop()); r.save(0); r.reset()
    for t in (2,3): r.load(0,'U'); print('hop',r.hop()); r.save(t); r.reset()
    open('../out/%s_O.bin'%tag,'wb').write(r.card)
