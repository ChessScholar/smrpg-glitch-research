# The whole game as one map: rooms, world map stops and script commands (JP 1.0) -> data/graph.pkl
# Generous on purpose: walls, people in the way and distances are ignored. A path stops at every scripted fight.
import pickle,sys
from lib import H,G
import smrpg_static as S, smrpg_events as E, os
R=S.Rom(os.path.dirname(H)+r'\smrpg-calculator\jp.sfc',H+r'\py\names.json'); b=R.b
FI=lambda a,k:(a-0x7040)*8+k                # flag number 0-767
def start(i):
    base,s,l=R.event_bounds(i); return s if l>0 else None
def loc(n):
    o=0x3EF830+16*n; w=lambda k:b[o+k]|b[o+k+1]<<8; nb=[]
    for k in range(4):
        v=w(8+2*k)
        if v!=0xFFFF: nb.append((((v&0x1FF)>>3)+0x7045,v&7,b[o+9+2*k]>>1))
    return bool(b[o+3]&0x40),w(4)&0xFFF,b[o+6],b[o+7],nb
nodes={}; N=[]                              # key -> number; N[i] = [writes, plain targets, conditional targets]
def nid(k):
    if k not in nodes: nodes[k]=len(N); N.append(None); todo.append(k)
    return nodes[k]
todo=[]
def ev(i,out):
    if 0<=i<4096:
        s=start(i)
        if s: out.append(nid(('A',s)))
def build():
    for L in range(510): nid(('L',L))
    for w in range(56): nid(('W',w))
    while todo:
        k,v=todo.pop(); me=nodes[(k,v)]; wr=[]; pl=[]; co=[]
        if k=='L':
            for x in R.exits(v):
                if x['type']==0: 
                    if x['dest']<510: pl.append(nid(('L',x['dest'])))
                elif x['dest']<56: pl.append(nid(('W',x['dest'])))
            m,en,fs=R.fields(v)
            if en is not None: ev(en&0xFFF,pl)
            for f in fs: ev(f['event'],pl)
            for g in R.npcs(v):
                for it in g['instances']:
                    if 'event' in it: ev(it['event'],pl)
        elif k=='W':
            go,e,A,B,nb=loc(v)
            if go: pl+=[nid(('W',x)) for x in (A,B) if x<56]
            else: ev(e,pl)
            for a,bit,d in nb:
                if d<56: co.append((FI(a,bit),1,nid(('W',d))))
        else:
            op,p1=b[v],b[v+1]; n=max(S.event_cmd_length(op,p1,b[v:v+256],0),1)
            d=E.decode('ev',v,bytes(b[v:v+n]),v&0xFF0000)
            for a,bit,w,how,val in d['w']:
                if isinstance(a,int) and bit is not None and 0x7040<=a<0x70A0 and val in(0,1): wr.append((FI(a,bit),val))
            for key in('bg_event','jump_event','call_event','at_return_event','npc_event'):
                if key in d: ev(d[key],pl)
            if 'warp' in d and d['warp']['level']<510: pl.append(nid(('L',d['warp']['level'])))
            if 'location' in d and d['location']<56: pl.append(nid(('W',d['location'])))
            fall=not(d.get('end') or d.get('ret') or op in(0xFE,0xFF,0xD0,0xFB) or 'goto' in d)
            for t,test in d['cond']:
                if test[0]=='bit' and 0x7040<=test[1]<0x70A0:
                    f=FI(test[1],test[2]); co.append((f,test[3],nid(('A',t))))
                    if fall: co.append((f,1-test[3],nid(('A',v+n)))); fall=False
                else: pl.append(nid(('A',t)))
            for key in('goto','gosub'):
                if key in d: pl.append(nid(('A',d[key])))
            if 'battle' in d: pl=[('F',v,x) for x in pl]; pl=[]; fall=False; wr.append((-1,v))
            if fall: pl.append(nid(('A',v+n)))
        N[me]=[wr,sorted(set(pl)),co]
    inv=[None]*len(N)
    for k,i in nodes.items(): inv[i]=k
    pickle.dump((N,inv),open(H+'/data/graph.pkl','wb')); return N,inv
if __name__=='__main__':
    import time; t=time.time(); X,inv=build(); print(len(X),'nodes','%.1f s'%(time.time()-t))
