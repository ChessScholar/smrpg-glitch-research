# movement scripts (standalone and inside event commands): every command that switches an object (F2, F4) or its trigger (F3, F6) back on for good
from scan import R,E,H
from smrpg_static import parse_action,parse_action_bytes,embedded_queue
import collections
def info(n,slot):
    k=0
    for g in R.npcs(n) or []:
        for i in g['instances']:
            if k==slot: return (i.get('event',i.get('pack')),'type %d'%g['engage'],'trig %d'%g['trigger'])
            k+=1
cnt=collections.Counter(); rows=[]; bad=[]; seen=0
def look(src,cmds):
    global seen
    for o,c in cmds:
        seen+=1
        if c[0] in(0xF2,0xF3) and len(c)>=3:
            w=c[1]|c[2]<<8; s=((w>>9)&63)-20; on='on' if w&0x8000 else 'off'; cnt['%02X %s'%(c[0],on)]+=1
            if w&0x8000: rows.append((src,c.hex(),'L%d object %d'%(w&0x1FF,s),info(w&0x1FF,s)))
        elif c[0] in(0xF4,0xF5,0xF6,0xF7):
            cnt['%02X'%c[0]]+=1
            if c[0] in(0xF4,0xF6): rows.append((src,c.hex(),'itself'))
for a in range(1024):
    b,s,cm,ex=parse_action(R,a); look('action %d'%a,cm); ex or bad.append(('action',a))
for ev,(b,cm) in E.items():
    for o,c in cm:
        q=embedded_queue(c) if c[0]<=0x2F else None
        if q and q[0]:
            cs,ex=parse_action_bytes(q[0],o); look('ev%d obj %02X rooms %s'%(ev,c[0],sorted({x[1] for x in H[ev]})[:4]),cs); ex or bad.append((ev,hex(o)))
print('movement commands read',seen,'not parsed to the end',len(bad),bad[:6]); print(dict(cnt)); [print(r) for r in rows]
