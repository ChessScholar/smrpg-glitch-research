# for each event: rooms + object slots that run it, and every script that switches those objects or their triggers back on
exec(open('refs.py').read().split("def up(")[0])
from scan import E
def slots(ev):
    o=[]
    for n in range(510):
        k=0
        for g in rom.npcs(n) or []:
            for i in g['instances']:
                if i.get('event')==ev: o.append((n,k,i.get('x'),i.get('y'),i.get('z')))
                k+=1
    return o
F=[]                                            # (ev, off, op, level, obj, on)
for ev,(b,cm) in E.items():
    for off,c in cm:
        if c[0] in (0xF2,0xF3): 
            v=c[1]|c[2]<<8; F.append((ev,off,c[0],v&0x1FF,(v>>9)&0x3F,bool(v&0x8000)))
LOC=collections.defaultdict(list) if 'collections' in globals() else None
if __name__=='__main__':
    for ev in map(int,sys.argv[1:]):
        s=slots(ev); print('ev',ev)
        for n,k,x,y,z in s:
            hit=[('F2 presence' if op==0xF2 else 'F3 trigger','ON' if on else 'off','ev%d'%e) for e,_,op,l,ob,on in F if l==n and ob in (k,k+0x14)]
            # scripts in the same room that use F4 (summon) or F6 (enable trigger) on the touched object
            print('  L%d "%s" object %d at (%s,%s,%s) switched by'%(n,rom.level_name(n)[:38],k,x,y,z),hit)
    print('scripts with F6 (re-enable current trigger):',[ev for ev,(b,cm) in E.items() if any(c[0]==0xF6 for o,c in cm)][:60])
    print('F2/F3 examples of object numbers',sorted({q[4] for q in F}))
