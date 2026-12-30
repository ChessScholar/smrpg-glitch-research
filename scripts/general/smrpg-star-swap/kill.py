from nav import *
ex=lambda e,k:e.wram[S+k*20+10]|e.wram[S+k*20+11]<<8
def P(R,b,h,r): R.do(b,h); R.do('',r)
def start(tag,swap,wait=0):
    R=Rec(tag)
    if wait: R.do('',wait)
    for b,n in (walk(R.e,(224,781),(2,1)) if wait else json.load(open('../out/path_%s.json'%tag))): R.do(b,n)
    R.do('B',1); R.do('X',2); R.do('',130)
    if swap:
        for _ in range(6): P(R,'D',2,14)
        P(R,'A',2,60); P(R,'A',2,30); P(R,'R',2,20); P(R,'D',2,20); P(R,'A',2,60)
    order=list(R.e.iram[0x33:0x38]); shot_s=R.e.save(); shot(R.e,'../out/menu_%s%d.png'%(tag,swap)); R.e.load(shot_s)
    for _ in range(4):
        if R.e.wram[0xB]==0xC3: P(R,'B',2,70)
    return R,order
def beam(R,need,T=70,W=14):
    """buttons-only beam search for EXP; reads memory to choose, writes none"""
    e=R.e; t0=time.time(); x0=ex(e,4); B=[(0,e.save(),[],x0)]; best=None; f0=e.frame
    for depth in range(200):
        C={}
        for sc,s,path,_ in B:
            for d in DIRS+('LB','RB','UB','DB'):
                n=10
                e.load(s); e.step(d[:-1]+'B' if d.endswith('B') and len(d)==2 else d,n)
                if not ok(e) or not e.flag(0x7076,0): continue
                x=ex(e,4); p=e.pos(); g=x-x0
                near=min([abs(o[0]-p[0])+abs(o[1]-p[1])+abs(o[2]-p[2]) for k,o in objs(e).items() if k in KILL and o[0]<3000 and alive(e,k)] or [999])
                key=(p[0]//12,p[1]//12,p[2]//24,g); v=g*12-near
                if key not in C or C[key][0]<v: C[key]=(v,e.save(),path+[[d,n]],x)
        if not C: break
        B=sorted(C.values(),key=lambda c:-c[0])[:W]
        if best is None or B[0][3]>best[3]: best=B[0]
        if best[3]-x0>=need or time.time()-t0>T: break
    return best,depth,round(time.time()-t0)
KILL=set(range(7,28)); 
def alive(e,k): return e.bwram[0x2000+0x60*k+1]!=255
if __name__=='__main__':
    R,o=start('JP',1); e=R.e
    print('order',o,'exp',[ex(e,k) for k in range(5)],'menu',hex(e.wram[0xB]),'star',e.flag(0x7076,0),e.pos()); s=e.save()
    # which objects vanish / give EXP: idle and look
    print(objs(e)); shot(e,'../out/after.png'); e.load(s)
    b,d,t=beam(R,100,45); print('exp gain',b[3]-602,'depth',d,'sec',t); e.load(b[1]); print(e.pos(),objs(e))
    json.dump(b[2],open('../out/kill_JP.json','w'))
