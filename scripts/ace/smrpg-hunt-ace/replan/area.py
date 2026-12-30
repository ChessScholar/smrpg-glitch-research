# same search, but the swap room and the event room must be joined by doors (the world map reloads the table)
exec(open('plan4.py').read().split("M=[(a,b,v) for (a,b),v in moves.items()]")[0].replace("moves={}","moves={}\nAREA={}\ndef find(r):\n    while AREA.setdefault(r,r)!=r: r=AREA[r]\n    return r\nfor r in range(510):\n    near=[x['dest'] for x in acc.R.exits(r) if x['type']==0]\n    for ev,how in acc.hosts(r).items():\n        if how.startswith('floor'): near+=list(acc.warps(ev))\n    for d in near:\n        if d<510: AREA[find(r)]=find(d)\n").replace("moves[a,b]=(cost,R,s,171+c,ev)","moves[a,b]=(cost,R,s,171+c,ev)").replace("            for c in {x[0]//64 for x in cmds}:","            if find(R)!=find(host[ev][1]): continue\n            for c in {x[0]//64 for x in cmds}:"))
M=[(a,b,v) for (a,b),v in moves.items()]; M.sort(key=lambda m:m[2][0])
W=pickle.load(open('../../out/writes.pkl','rb'))
for (a0,bit,wd),lst in W.items():
    if a0==0x7081 and bit is not None:
        for ev,raw,how,val in lst:
            if ev in host and str(how) in ('set','clr'): M.append(((1<<bit,0) if how=='set' else (0,1<<bit))+((99,None,None,None,ev),))
pickle.dump(([],M,host,EV,s0),open('../out/plan_area.pkl','wb'))
big={}
for r in dist: big.setdefault(find(r),[]).append(r)
print('different moves',len(M),'largest joined areas',sorted(map(len,big.values()))[-5:])
def spec(op,lo,hi):
    return 0xFF|0xFF<<8|(0xFF<<16 if lo is not None else 0)|(hi[0]<<24), 0x66|op<<8|((lo or 0)<<16)|hi[1]<<24
def solve(m,v):
    more=True
    while more:
        more=False
        for a,b,_ in M:
            if (a|b)&m and not(a&m&~v) and not(b&m&v): m&=~(a|b); more=True
    return m
for n,(lo,hi) in {'any low RAM (the current target)':(None,(0xE0,0)),'joypad 4219':(0x19,(255,0x42)),'joypad 4218':(0x18,(255,0x42)),'I-RAM 3xxx':(None,(0xF8,0x30)),'save RAM window 6xxx':(None,(0xE0,0x60))}.items():
    m,v=spec(0x20,lo,hi); left=solve(m,v); print('JSR',n,':','reachable' if not (s0^v)&left else 'not reachable, %d bits stuck'%bin((s0^v)&left).count('1'))
# party byte alone
left=solve(0xFF,0x66); print('party byte $7081 = 66 alone:', 'reachable' if not (s0^0x66)&left else 'not reachable, %d bits stuck'%bin((s0^0x66)&left).count('1'))
