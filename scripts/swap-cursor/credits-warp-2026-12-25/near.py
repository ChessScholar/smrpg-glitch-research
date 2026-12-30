# credits routes that use only words the game sets itself, with table visits, event rooms and the last menu all close to the world map
import sys,io,contextlib,heapq,time
MAXD=int(sys.argv[1]) if len(sys.argv)>1 else 1; sys.argv=['x','JP']; T0=time.time()
with contextlib.redirect_stdout(io.StringIO()):
    import cred3 as D
from collections import defaultdict
acc=D.acc; L=acc.L; Q=D.Q; walk=D.walk; TG=D.TG; b=acc.b; R=acc.R
dep={}; q=[]
for n in acc.LOCS:
    o=0x3EF830+16*n
    if not b[o+3]&0x40:
        for l in acc.warps((b[o+4]|b[o+5]<<8)&0xFFF): 
            if l<510: dep.setdefault(l,0); q.append(l)
for l in q:
    nx=[x['dest'] for x in R.exits(l) if x['type']==0]
    for ev in acc.hosts(l): nx+=list(acc.warps(ev))
    for x in nx:
        if x<510 and x not in dep: dep[x]=dep[l]+1; q.append(x)
SET=set(int(x,16) for x in '81 87 88 89 8A 8B 8C 8D 8E 8F 90 91 92 B4 B5 B6 B7 B8 B9 BA BB BC BD BE BF C0 C1 C2 C3 C4 C5 C6 C7 C8 C9 CA CB CC CD CE DB DC DD DE DF E0 E1 E2 F1 FC FD FE FF'.split())
if __name__=='__main__':
    print('map rooms',['%03X'%l for l in dep if dep[l]==0])
    EVn={}
    for ev,x in D.EV.items():
        h=[(dep.get(int(r[0][:3],16),9),r[0],r[1]) for r in Q.H[ev] if len(r)>1 and r[1]!='npc']
        if h and min(h)[0]<=MAXD: EVn[ev]=(x,min(h))
    print('events near',len(EVn),{k:v[1] for k,v in EVn.items()})
    for v in sorted(SET):
        if not D.av[v] or D.stab[v]<.9: continue
        ends=[(min(walk([(s,226)])[0] for s in ss)+60*dep.get(A,9),A,ss[:3]) for A,ss in D.av[v].items() if dep.get(A,9)<=MAXD+1]
        if not ends: continue
        op=defaultdict(list)
        for A in Q.easy:
            if dep.get(A,9)>MAXD+1 or A not in D.r: continue
            m=D.M[A]
            for ev,(x,h) in EVn.items():
                for c in {rm//64 for rm,_,_ in x}:
                    y=[(rm%64*2,o,st) for rm,o,st in x if rm//64==c]
                    for s in Q.src:
                        a=0; cl=0
                        for k,o,st in y:
                            i=(m[0x80*s+k]|m[0x80*s+k+1]<<8)+o
                            for vv,bb in D.C.where.get(i,()):
                                if vv==v:
                                    if st: a|=1<<bb; cl&=~(1<<bb)
                                    else: cl|=1<<bb; a&=~(1<<bb)
                        if a or cl: op[(a,cl)].append((walk([(s,171+c)])[0]+60*dep[A]+40*h[0],A,s,171+c,ev,h))
        best={k:min(z) for k,z in op.items()}
        dist={D.W[v]:0}; path={D.W[v]:[]}; H_=[(0,D.W[v])]; done=set(); hits=[]
        while H_ and len(done)<30000:
            d,w=heapq.heappop(H_)
            if w in done: continue
            done.add(w)
            if (w&0x1FF) in TG and w&0x8000 and 'credits' in TG[w&0x1FF]: hits.append((d,w)); 
            if len(hits)>=2: break
            if len(path[w])>=5: continue
            for (a,cl),z in best.items():
                w2=(w|a)&~cl; nd=d+z[0]
                if nd<dist.get(w2,1e9): dist[w2]=nd; path[w2]=path[w]+[((a,cl),z)]; heapq.heappush(H_,(nd,w2))
        for d,w in hits:
            print('index %02X %04X>%04X %s cost %d + end %s'%(v,D.W[v],w,TG[w&0x1FF],d,min(ends)[:3])); 
            for (a,cl),z in path[w]: print('      +%04X -%04X'%(a,cl),z[0],'%03X %s'%(z[1],L[z[1]][:20]),z[2:5],z[5],'| others',[('%03X'%q[1],q[2],q[3],q[4],q[5][1]) for q in sorted(op[(a,cl)])[1:4]])
    print(round(time.time()-T0),'s')
