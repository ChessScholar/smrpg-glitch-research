# world-map bits, party commands and who opens which level. US by default.
import sys,json,smrpg_events as E, smrpg_static as S
from paths import ROMS
t=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in ROMS else 'US'
rom=S.Rom(ROMS[t]); names=json.load(open('names.json'))
home={}
for lv in range(510):
    m,en,fs=rom.fields(lv)
    if en is not None: home.setdefault(en&0xFFF,set()).add('%d:entr'%lv)
    for f in fs: home.setdefault(f['event'],set()).add('%d:fld'%lv)
    for g in rom.npcs(lv):
        for it in g['instances']:
            if 'event' in it: home.setdefault(it['event'],set()).add('%d:npc'%lv)
call={}
D={}
for i in range(4096):
    try: D[i]=E.decode_event(rom,i)[2]
    except Exception: continue
    for o in D[i]:
        if o['op'] in (0xD0,0xD1): call.setdefault(int.from_bytes(bytes.fromhex(o['raw'])[1:3],'little')&0xFFF,set()).add(i)
def homes(ev,seen=None):
    seen=seen or set(); out=set(home.get(ev,()))
    for c in call.get(ev,()):
        if c not in seen: seen.add(c); out|=homes(c,seen)
    return out
if __name__=='__main__':
    rows=[]
    for i,ops in D.items():
        for o in ops:
            if o['op']==0x36: print('PARTY ev',i,'%06X'%o['off'],o['raw'],sorted(homes(i))[:6])
            for a,b,w,how,v in o['w']:
                if isinstance(a,int) and 0x7064<=a<=0x706F: rows.append((a,b,i,o['raw'],how,v))
    for r in sorted(rows,key=lambda r:(r[2],r[0],r[1] or 0)): print('WM %04X.%s ev%d %s %s'%(r[0],r[1],r[2],r[4:],' '.join(sorted(homes(r[2]))[:6])))
