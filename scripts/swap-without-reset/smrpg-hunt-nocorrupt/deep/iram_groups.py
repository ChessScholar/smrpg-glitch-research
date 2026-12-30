# upper bound of sprite groups on one screen per room (body+split+shadow=3 per object, 1 per overlay), camera anywhere
import sys; sys.path.insert(0,r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts')
import smrpg_static as S,json; from paths import ROMS
rom=S.Rom(ROMS['JP']); r=rom.b; w=lambda a:r[a]|r[a+1]<<8
names=json.load(open(r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts\names.json'))
b=w(0x1D0036); out=[]
for n in range(510):
    P=[]
    s,e=w(0x1D0000+b+2*n),w(0x1D0000+b+2*n+2)
    for o in range(0x1D0000+s,0x1D0000+e,4):
        x,y=S.cell_center(r[o]&127,r[o+1]&127); z=((r[o+1]|r[o+2]<<8)&0x1F80)>>4; P.append((x,y-z,1))
    ob=0
    for g in rom.npcs(n):
        for it in g['instances']:
            x,y=S.cell_center(it['x'],it['y']); P.append((x,y-it['z']*16,3)); ob+=1
    best=0
    xs=sorted({p[0] for p in P}); ys=sorted({p[1] for p in P})
    for x0 in xs:
        for y0 in ys:
            c=sum(p[2] for p in P if x0<=p[0]<=x0+300 and y0<=p[1]<=y0+290)
            best=max(best,c)
    out.append((best+3,n,ob,(e-s)//4))
out.sort(reverse=True); nm=lambda n:(names.get(str(n)) if isinstance(names,dict) else names[n])
for t in out[:25]: print(t,names[str(t[1])] if isinstance(names,dict) and str(t[1]) in names else (names[t[1]] if isinstance(names,list) else ''))
