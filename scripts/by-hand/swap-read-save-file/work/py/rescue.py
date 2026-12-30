"""rescue.py CARD OUT GAPSD SEED SECONDS : 2nd Reset with random timing. every try starts from a fresh copy of the card with the near miss (slot 1) and the traded save (slot 2). B is just mashed."""
import importlib,time; T=importlib.import_module('try'); from cam import *; import scan
def mashjump(L):
    e,r=L.e,L.rng; L.st('A',r.randint(2,6)); L.st('',r.randint(5,120))
    for i in range(80):
        L.st('UB',r.randint(2,5)); L.st('U',r.randint(3,6))
        if mode(e)!=0xC0 and i>5 and e.room()==0x151 and e.wram[0xB]==0xC3: return True
    return False
def one(L,g,N,tg=0,mean=35.6):
    """returns word, t. mean: middle of the window (26.0 to 28.0 ms after A is read, empty slot) plus half a frame"""
    e,r=L.e,L.rng
    if not L.pick(1) or not mashjump(L) or not L.saveask(tg): return 'lost',0
    b=T.S(e,tg); gap=r.gauss(mean,g); w=r.uniform(0,T.F); c,N7=L.reset(gap-w,tg); L.tofs(); x=T.S(e,tg)
    return ('same' if x==b else 'empty' if x[0]==255 or not T.ok(x) else 'HIT' if x[0x3C2]==3 and x[0x452]&4 else 'late' if x==N else 'late' if not x[0x452]&4 else 'other'),gap-w
if __name__=='__main__':
    a=sys.argv; card=open(a[1],'rb').read()[:0x2000]; L=T.Lab(card,random.Random(int(a[4]))); L.tofs(); W=open(a[2],'a'); t0=time.time(); N=T.S(L.e,1)
    while time.time()-t0<float(a[5]):
        L.n=0; r,t=one(L,float(a[3]),N); W.write('%s %s %.3f %d %s\n'%(a[3],r,t,L.n,L.line)); W.flush()
        if r=='HIT': open(a[2]+'.hit','wb').write(bytes(L.e.bwram[:0x2000]))
        L.put(); L.tofs()
