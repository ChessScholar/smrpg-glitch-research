# Every ordered pair of saves, every stopping point -> out/lookup.sqlite
import sqlite3,time,os,sys
from multiprocessing import Pool
from lib import *
L=load(); 
def work(a):
    N=L[a]; R=[]; P=[]
    for o,O in enumerate(L):
        if o==a or N.d==O.d: continue
        b=bits(N,O); P.append((N.key,O.key,max(N.step,O.step),' '.join('%s%s'%('+' if v else '-',flagname(i,k)) for i,k,v in b)))
        same=N.d[0x3C0:0x3C2]==O.d[0x3C0:0x3C2] and N.d[0x3C9:0x3D4]==O.d[0x3C9:0x3D4]
        for m in 'ABC':
            if m=='B' and not same: continue
            for c1,c2,off in runs(N,O,m):
                d,r=content(N,O,c1,m); s=sgn(off); p=party(d)
                nb=sum(1 for i,k,v in b if i<c1)
                R.append((N.key,O.key,m,c1,c2,c2-c1+1,s,r,p and len(p),''.join(map(str,p)),d[0x452]>>2&1,d[0x4C5],d[0],nb,max(N.step,O.step)))
    return R,P
if __name__=='__main__':
    t=time.time(); f=H+'/out/lookup.sqlite'; tmp=f+'.new'
    if os.path.exists(tmp): os.remove(tmp)
    db=sqlite3.connect(tmp); db.execute('pragma journal_mode=off'); db.execute('pragma synchronous=off')
    db.execute('create table cut(new text,old text,mode text,c1 int,c2 int,points int,off int,room text,size int,party text,swap int,stars int,lv int,nbits int,latest real)')
    db.execute('create table pair(new text,old text,latest real,bits text)'); n=0
    with Pool() as p:
        for R,P in p.imap_unordered(work,range(len(L))): db.executemany('insert into cut values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',R); db.executemany('insert into pair values(?,?,?,?)',P); n+=len(R)
    db.execute('create index i1 on cut(new,old,mode)'); db.execute('create index i2 on cut(swap,mode,points)'); db.commit(); db.close(); os.replace(tmp,f)
    print(len(L),'saves',n,'stretches','%.1f s'%(time.time()-t),os.path.getsize(f)>>20,'MB')
