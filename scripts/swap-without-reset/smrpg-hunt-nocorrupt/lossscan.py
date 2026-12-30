# static: every script fight (4A pack / 49), and what the script does on a LOSS and on a RUN. A path that never tests the bit and carries on = lost or ran counts as won.
from wm import D,homes
from trace56 import AD
from absfind import r
import collections,sys
def form_run(p):
    o=0x39222A+4*p; return [r[o+j]|(0x100 if r[o+3]>>j&1 else 0) for j in range(3)]
def walk(ev,k,lost,ran):
    # follow the script with the fight result known; report how it ends
    st=[(ev,k,(),())]; seen=set(); out=set(); flags=set()
    while st and len(seen)<3000:
        s=st.pop()
        if s in seen: continue
        seen.add(s); e,k,c,kn=s; ops=D.get(e)
        if not ops or k>=len(ops): out.add('?'); continue
        o=ops[k]; b=bytes.fromhex(o['raw']); op=b[0]; K=dict(kn)
        if op==0xFB: out.add('GAMEOVER'); continue
        if op in (0x4A,0x49): out.add('next fight'); continue
        if op==0x68: out.add('warp'); continue
        if op in (0xFE,0xFF):
            if c: st.append((c[-1][0],c[-1][1],c[:-1],kn))
            else: out.add('returns')
            continue
        if op in (0xA0,0xA1,0xA2) : flags.add('%04X.%d'%(0x7040+(op-0xA0)*0x20+(b[1]>>3),b[1]&7)); K['%04X.%d'%(0x7040+(op-0xA0)*0x20+(b[1]>>3),b[1]&7)]=1
        if op in (0xA4,0xA5,0xA6): K['%04X.%d'%(0x7040+(op-0xA4)*0x20+(b[1]>>3),b[1]&7)]=0
        if op in (0x36,) : flags.add('party')
        if op==0xF2: flags.add('object %s'%o['raw'])
        kn2=tuple(sorted(K.items()))
        n=[(e,k+1)]; cc=c
        if op in (0xD0,0xD1):
            if op==0xD1 and len(c)<4: cc=c+((e,k+1),)
            n=[((b[1]|b[2]<<8)&0xFFF,0)]
        elif op in (0xD2,0xD3):
            t=AD.get((o['off']&0xFF0000)|b[1]|b[2]<<8)
            if op==0xD3 and len(c)<4: cc=c+((e,k+1),)
            n=[t] if t else []
        elif o['cond']:
            t=[AD[x[0]] for x in o['cond'] if x[0] in AD]; known=None; cd=o['cond'][0][1]
            if cd[0]=='bit':
                key='%04X.%d'%(cd[1],cd[2]); v={'7040.0':lost,'7040.1':ran}.get(key,K.get(key))
                if v is not None: known=(v==cd[3])
            n=t if known is True else n if known is False else n+t
        for x in n: st.append((x[0],x[1],cc,kn2))
    return out,flags
rows=[]
for i,ops in sorted(D.items()):
    for k,o in enumerate(ops):
        b=bytes.fromhex(o['raw'])
        if b[0] not in (0x4A,0x49): continue
        p=(b[1]|b[2]<<8) if b[0]==0x4A else None
        w,fw=walk(i,k+1,0,0); l,fl=walk(i,k+1,1,0); rn,fr=walk(i,k+1,0,1)
        runv=[r[0x39C000+0x1A*f+0x19] if False else None for f in ([] if p is None else form_run(p))]
        rows.append((i,k,p,w,l,rn,fw,fl,fr))
print('fight commands',len(rows))
print('== LOSS never reaches Game Over:')
for i,k,p,w,l,rn,fw,fl,fr in rows:
    if 'GAMEOVER' not in l: print(' ev%d op%d pack %s rooms %s | loss: %s | same story bits as a win: %s %s'%(i,k,p,sorted(homes(i))[:4],sorted(l),fw==fl,sorted(fl)[:6]))
print('== RUN sets the same story bits as a win (and there are some):')
for i,k,p,w,l,rn,fw,fl,fr in rows:
    if fr==fw and fw: print(' ev%d op%d pack %s rooms %s | run: %s | %s'%(i,k,p,sorted(homes(i))[:4],sorted(rn),sorted(fr)[:6]))
