# the end of the route from a second hit (slot 1): scene -> inn -> save, power off, load -> Swap Bowser to place 6 -> save ... until no Bowser
from legB import *
def cell(p): return (0,p-2) if p<=3 else (1,p-4)
class End:
    def __init__(s,r): s.r=r; s.e=r.e
    def swapscreen(s):
        e=s.e; s.r.P('X',110,2)
        for _ in range(14):
            if e.wram[0x91C+e.wram[0x928]]==7: break
            s.r.P('D',14)
        s.r.P('A',110)
    def goto(s,c):
        for _ in range(12):
            col,row=s.e.wram[0x929],s.e.wram[0x92A]
            if (col,row)==c: return
            s.r.P(('R' if c[0]>col else 'L') if col!=c[0] else ('D' if c[1]>row else 'U'),14)
    def swap(s,a,b):
        s.goto(cell(a)); s.r.P('A',20); s.goto(cell(b)); s.r.P('A',60); s.r.say('   swap places',a,b,'->',s.r.party())
    def close(s):
        for _ in range(6):
            if s.e.wram[0xB]==0xC0 and s.e.iram[0x180]==1: break
            s.r.P('B',90)
    def rounds(s,slot=0):
        r=s.r; e=s.e; n=0
        while True:
            L=list(e.iram[0x33:0x33+e.iram[0x32]])
            if 2 not in L: break
            if L[5]!=2:
                s.swapscreen()
                p=L.index(2)+1
                if p>3: s.swap(2,p); p=2
                s.swap(p,6); s.close()
            while e.room()==INN and e.pos()[:2]!=(32,104) and not r.corner(): pass
            r.hop(); r.save(slot); r.reset(); n+=1; r.load(slot); 
            if n>6: break
        r.say('rounds of save + reload',n,'END party',r.party(),'swap',e.flag(0x7062,2)); return 2 not in list(e.iram[0x33:0x39])
def final(r,pic):
    e=r.e; r.load(0); r.tower(); r.home(); r.srch((496,672),337); r.corner(); ok=End(r).rounds(0); End(r).swapscreen(); shot(e,'../out/%s_end.png'%pic); return ok
if __name__=='__main__':
    seed=int(sys.argv[1]); cut=int(sys.argv[2],16); c=bytearray(open('../out/C1.bin','rb').read()); O=bytes(c[:0x7FE]); N=bytes(c[0x800:0xFFE]); c[0:0x7FE]=N[:cut]+O[cut:]
    r=Legs(c,seed); print('no Bowser, Swap on:',final(r,'D%d'%seed))
