# Story flag list from the JP 1.0 event scripts -> data/flags_raw.json. Everything here is read from the ROM.
import sys,os,json,collections,struct
from lib import H,load,flagname
import smrpg_static as S, smrpg_events as E
ROOT=os.path.dirname(H); R=S.Rom(ROOT+r'\smrpg-calculator\jp.sfc',H+r'\py\names.json'); b=R.b
US=open(ROOT+r'\us.sfc','rb').read()
sys.path.insert(0,ROOT+r'\SMRPG-LazyLocke\bot\analysis\tools'); import smrpg_text as T
MON=json.load(open(ROOT+r'\monster_names.json',encoding='utf8'))
G=json.load(open(H+'/data/game.json',encoding='utf8')); IT={int(k):v[1] for k,v in G['items'].items()}
rn=lambda r:G['rooms'][r] if r<len(G['rooms']) else 'room %X'%r
EV={}
for i in range(4096):
    try: EV[i]=E.decode_event(R,i)[2]
    except Exception: EV[i]=[]
HOW=collections.defaultdict(list)
for L in range(510):
    mu,ent,f=R.fields(L)
    if ent is not None: HOW[ent&0xFFF].append((L,'on entering'))
    for x in f: HOW[x['event']].append((L,'floor spot'))
    for g in R.npcs(L):
        for i in g['instances']:
            if 'event' in i: HOW[i['event']].append((L,'box' if g['engage']==1 else 'person or thing'))
def loc(n):
    o=0x3EF830+16*n; w=lambda k:b[o+k]|b[o+k+1]<<8; nb=[]
    for k in range(4):
        v=w(8+2*k)
        if v!=0xFFFF: nb.append((((v&0x1FF)>>3)+0x7045,v&7,b[o+9+2*k]>>1))
    v=w(4)&0xFFF; s=w(2)
    return bool(b[o+3]&0x40),v,b[o+6],b[o+7],nb,(((s&0x1FF)>>3)+0x7045,s&7)
MAPEV=collections.defaultdict(list)
for n in range(56):
    go,ev,A,B,nb,sh=loc(n)
    if not go: MAPEV[ev].append(n)
CALL=collections.defaultdict(set)
for i,ops in EV.items():
    for d in ops:
        for k in ('jump_event','call_event','bg_event','at_return_event','npc_event'):
            if k in d: CALL[d[k]].add(i)
def roots(ev):
    seen={ev}; q=[ev]; out=[]
    while q:
        x=q.pop(0); out+= [(L,h) for L,h in HOW.get(x,())]+[(-n,'world map stop') for n in MAPEV.get(x,())]
        if out and x!=ev: pass
        for y in CALL.get(x,()):
            if y not in seen and len(seen)<30: seen.add(y); q.append(y)
        if out: break
    return out
def where(ev):
    c=collections.OrderedDict()
    for L,h in roots(ev): c.setdefault(('map: '+G['maps'][-L]) if L<0 or h=='world map stop' else rn(L),h)
    return [[k,v] for k,v in list(c.items())[:4]]
def pack(p):
    o=0x39222A+4*p; f=b[o]|(b[o+3]&1)<<8; q=0x39C000+26*f; ids=[]
    for k in range(8):
        if b[q]>>(7-k)&1: ids.append(b[q+2+3*k])
    return sorted({MON[i].title() for i in ids})
def note(d):
    op=d['op']
    if 'party' in d: return ('%s joins' if d['party'][0]=='add' else '%s leaves')%dict(enumerate('Mario Peach Bowser Geno Mallow'.split())).get(d['party'][1]&7,'?')
    if isinstance(d.get('battle'),int): return 'fight: '+', '.join(pack(d['battle']))
    if 'item' in d: return ('gives ' if d['item'][0]=='add' else 'takes ')+IT.get(d['item'][1],'item %X'%d['item'][1])
    if 'coins' in d: return '%d %s'%(d['coins'][1],'coins' if d['coins'][0]=='coins' else 'Frog Coin')
    if op==0xFD and d.get('fd') in(0x50,0x51): return 'gives an item'
    if op==0xFD and d.get('fd')==0x4B: return 'gives EXP'
    if op==0xFD and d.get('fd')==0x4A: return 'save menu'
    if op==0xFD and d.get('fd')==0x57: return 'more max FP'
    if op==0xFD and d.get('fd')==0x4D: return 'fd4d'
    if 'warp' in d: return 'goes to %s (%X)'%(rn(d['warp']['level']),d['warp']['level'])
    if 'location' in d: return 'world map at '+G['maps'][d['location']] if d['location']<56 else 'world map'
    if 'shop' in d: return 'opens shop %d'%d['shop']
    if 'objlvl' in d and isinstance(d['objlvl'].get('level'),int): 
        o=d['objlvl']; return '%s %s %d in %X'%('shows' if o['on'] else 'hides','thing' if o['op']=='presence' else 'trigger of thing',o['obj'],o['level'])
    if 'mod' in d and d['mod']['flag']: return 'changes %s of %X'%('walls' if d['mod']['kind']=='solid' else 'tiles',d['mod']['level'])
    return None
def dlg(d):
    if isinstance(d.get('dialog'),int):
        try: return ' '.join(T.dialog(US,d['dialog']).split())[:110]
        except Exception: return None
def stream(ops,i,n=30):
    """notable effects from command i on, following plain gotos"""
    idx={d['off']:k for k,d in enumerate(ops)}; out=[]; say=None; seen=set(); k=i
    while k is not None and k<len(ops) and k not in seen and len(seen)<n:
        seen.add(k); d=ops[k]; t=note(d)
        if t and t not in out: out.append(t)
        if say is None: say=dlg(d)
        if d.get('ret') or d.get('end'): 
            if len(seen)<=2 and not out: out.append('nothing happens')
            if 'jump_event' in d: out.append('goes on with event %d'%d['jump_event'])
            break
        k=idx.get(d['goto']) if 'goto' in d else k+1
    return out[:7],say
F=collections.defaultdict(lambda:dict(set=[],clr=[],chk=[],map=[]))
for ev,ops in EV.items():
    w=None; idx={d['off']:k for k,d in enumerate(ops)}
    for i,d in enumerate(ops):
        for a,bit,_,how,v in d['w']:
            if isinstance(a,int) and bit is not None and v in(0,1):
                w=w if w is not None else where(ev)
                near=[t for t in (note(x) for x in ops[max(0,i-25):i+12]) if t]; near=list(dict.fromkeys(near))[:8]
                say=next((q for q in (dlg(x) for x in reversed(ops[max(0,i-20):i+1])) if q),None)
                F[(a,bit)]['set' if v else 'clr'].append(dict(ev=ev,off='%06X'%d['off'],where=w,near=near,say=say))
        for t,test in d['cond']:
            if test[0]=='bit':
                w=w if w is not None else where(ev); j=idx.get(t); on=stream(ops,j) if j is not None else (['outside this event'],None); off=stream(ops,i+1)
                if not test[3]: on,off=off,on
                F[(test[1],test[2])]['chk'].append(dict(ev=ev,off='%06X'%d['off'],where=w,on=on[0],off_=off[0],say_on=on[1],say_off=off[1]))
for n in range(56):
    go,ev,A,B,nb,sh=loc(n)
    for a,k,d in nb: F[(a,k)]['map'].append(['path',n,d])
    F[sh]['map'].append(['shown',n,-1])
    if go: F[(((ev&0x1FF)>>3)+0x7045,ev&7)]['map'].append(['choice',n,[A,B]])
for a,k,ev_ in ((0x7062,2,'the menu shows Swap (いれかえ)'),): F[(a,k)]['chk'].append(dict(ev=-1,off='C3157B',where=[['X menu','code']],on=[ev_],off_=['no Swap'],say_on=None,say_off=None))
P=[s for s in load() if s.kind=='preset']; names={(int(f['snes'][1:],16),f['bit']):f['name'] for f in json.load(open(ROOT+r'\FxPakStudio-1.3.1-windows\FxPak Studio\smrpg-ram-map.json',encoding='utf8'))['namedFlags']}
out={}
for (a,k),v in sorted(F.items()):
    if not 0x7040<=a<=0x709F: continue
    h=''.join(str(s.d[a-0x7000+0x3F0]>>k&1) for s in P); 
    out['%04X.%d'%(a,k)]=dict(byte='%X'%(a-0x7000+0x3F0),bit=k,hist=h,first=h.find('1'),old_name=names.get((a,k)),**v)
json.dump(out,open(H+'/data/flags_raw.json','w',encoding='utf8'),ensure_ascii=False)
if __name__=='__main__':
    print(len(out),'flags;',sum(1 for v in out.values() if v['set']),'have a setter;',pack(167),pack(180))
    print({n:(loc(n)[5],loc(n)[4]) for n in (18,24,37)})
