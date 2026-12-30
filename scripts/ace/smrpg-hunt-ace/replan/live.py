# route search using only script lines that control flow can reach, and table blocks measured after walking in
import sys, io, contextlib, pickle, json
sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    import acc
OUT='../../out'
D=pickle.load(open(OUT+'/walkdumps.pkl','rb'))
L=json.load(open('names.json'))['LevelNames']
OFF={}
for ev in range(4096):
    for i,(o,r) in enumerate(acc.dec(ev)): OFF.setdefault(o['off'],(ev,i))
def live(ev,flags):
    """object commands reachable from the entry of ev; bit tests are decided with the saved flags"""
    seen=set(); q=[(ev,0,True)]; out={}
    while q:
        e,i,sure=q.pop()
        ops=acc.dec(e)
        if i>=len(ops):
            if ops and e<4095: q.append((e+1,0,sure))
            continue
        if (e,i) in seen: continue
        seen.add((e,i)); o,r=ops[i]
        if r[0]==0xF2 and len(r)>2:
            w=r[1]|r[2]<<8; ob=(w>>9)&0x3F
            if ob>=20: out[(e,i)]=(w&0x1FF,ob-20,w>>15,sure)
        if o.get('call_event') is not None: q.append((o['call_event'],0,sure))
        if r[0] in (0x40,0x44,0x45) and len(r)>2: q.append(((r[1]|r[2]<<8)&0xFFF,0,False))
        if o.get('jump_event') is not None: q.append((o['jump_event'],0,sure)); continue
        if o.get('ret') or o.get('end'): continue
        if o.get('restart'): q.append((e,0,sure)); continue
        def go(t,s):
            if t in OFF: q.append(OFF[t]+(s,))
        if o.get('goto') is not None: go(o['goto'],sure); continue
        conds=o.get('cond') or []
        if conds:
            tgt,test=conds[0]
            if len(conds)==1 and test[0]=='bit' and 0x7000<=test[1]<0x7200:
                on=flags[test[1]-0x7000+0x3000-0x2D20]>>test[2]&1
                if on==test[3]: go(tgt,sure)
                else: q.append((e,i+1,sure))
                continue
            for tgt,test in conds: go(tgt,False)
            q.append((e,i+1,False)); continue
        q.append((e,i+1,sure))
    return [out[k] for k in sorted(out)]
if __name__=='__main__':
    any_room=D[0x6C]
    for ev in (3183,2813,3190,3198,2308,593,575,455):
        x=live(ev,any_room[3]); print('event',ev,'commands reached',len(x),'sure',sum(1 for c in x if c[3]))
