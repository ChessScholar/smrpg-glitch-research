# compact gate view. g.py [US|JP] e1331 L232 ...  events: only flags, branches, fights, warps, party, sub-events. levels: exits, fields, NPC events
import sys,json,smrpg_events as E, smrpg_static as S
from paths import ROMS
N=json.load(open('names.json')); LN=N['LevelNames']; WN=N['WorldMapNames']
OP36='36'
def ln(l): return 'L%d %s'%(l,LN[l][:38] if l<len(LN) else '')
def fmt(o):
    r=bytes.fromhex(o['raw'])+b'\0'*6; op=r[0]; s=None
    t='->%04X'%(o['cond'][0][0]&0xFFFF) if o.get('cond') else ''
    fl=lambda base:'%04X.%d'%(base+(r[1]>>3),r[1]&7)
    if op in(0xA0,0xA1,0xA2): s='SET '+fl({0xA0:0x7040,0xA1:0x7060,0xA2:0x7080}[op])
    elif op in(0xA4,0xA5,0xA6): s='clr '+fl({0xA4:0x7040,0xA5:0x7060,0xA6:0x7080}[op])
    elif op in(0xD8,0xD9,0xDA): s='IF '+fl({0xD8:0x7040,0xD9:0x7060,0xDA:0x7080}[op])+t
    elif op in(0xDC,0xDD,0xDE): s='IFNOT '+fl({0xDC:0x7040,0xDD:0x7060,0xDE:0x7080}[op])+t
    elif op==0x68: s='WARP %s (%d,%d,%d)%s'%(ln(r[1]|(r[2]&1)<<8),r[3],r[4],r[5]&31,' +entr' if r[2]&0x80 else '')
    elif op==0x4B: s='MAP loc%d %s'%(r[1],WN[r[1]+9] if r[1]+9<len(WN) else '')
    elif op==0x4A: s='FIGHT pack %d'%r[1]
    elif op==0x49: s='FIGHT pack in 700E'
    elif op==0x36: s=('JOIN ' if r[1]&0x80 else 'LEAVE ')+['Mario','Peach','Bowser','Geno','Mallow'][r[1]&7]
    elif op==0xD0: s='GOTO ev%d'%((r[1]|r[2]<<8)&0xFFF)
    elif op==0xD1: s='CALL ev%d'%((r[1]|r[2]<<8)&0xFFF)
    elif op in(0x40,0x44,0x45): s='BG ev%d'%((r[1]|r[2]<<8)&0xFFF)
    elif op==0xD2: s='goto %02X%02X'%(r[2],r[1])
    elif op==0xF2: v=r[1]|r[2]<<8; s='%s obj%d in L%d'%('SHOW' if v&0x8000 else 'HIDE',(v>>9)&0x3F,v&0x1FF)
    elif op==0xF3: v=r[1]|r[2]<<8; s='%s trigger obj%d in L%d'%('EN' if v&0x8000 else 'DIS',(v>>9)&0x3F,v&0x1FF)
    elif op in(0x6A,0x6B): s='mod %s'%o['raw']
    elif op==0xFD and r[1]==0x46: s='AT RETURN ev%d'%((r[2]|r[3]<<8)&0xFFF)
    elif op in(0xFE,0xFF): s='ret'
    elif op==0xFB: s='GAMEOVER'
    elif o.get('cond') : s='%s if %s%s'%(o['raw'][:12],o['cond'][0][1],t)
    elif any(isinstance(a,int) and (a<0x7000 or a>0x701F) for a,*_ in o['w']): s='w %s %s'%(o['raw'][:12],['%04X'%a if isinstance(a,int) else a for a,*_ in o['w']])
    return s
def ev(rom,i):
    b,s,ops=E.decode_event(rom,i); out=['== ev%d %04X'%(i,s&0xFFFF)]
    for o in ops:
        f=fmt(o)
        if f: out.append('%04X %s'%(o['off']&0xFFFF,f))
    print(' | '.join(out))
def lv(rom,l):
    m,en,fs=rom.fields(l); print('==',ln(l),'entrance ev',en)
    for x in rom.exits(l): print('  exit (%d,%d,%d h%d w%d f%d)->%s %s'%(x['x'],x['y'],x['z'],x['h'],x['width'],x['f'],ln(x['dest']) if x['type']==0 else 'MAP loc%d'%x['dest'],(x.get('dx'),x.get('dy'),x.get('dz')) if x['type']==0 else ''))
    for f in fs: print('  field (%d,%d,%d h%d w%d f%d) ev%d'%(f['x'],f['y'],f['z'],f['h'],f['width'],f['f'],f['event']))
    n=[]; k=0
    for g in rom.npcs(l):
        for it in g['instances']:
            n.append('#%d(%d,%d,%d%s)%s'%(k,it['x'],it['y'],it['z'],'' if it['xb7'] else ' off','ev%d'%it['event'] if 'event' in it else 'pack%d'%it['pack'])); k+=1
    print('  npc',' '.join(n))
if __name__=='__main__':
    a=sys.argv[1:]; t='US'
    if a[0] in ROMS: t=a.pop(0)
    rom=S.Rom(ROMS[t])
    for x in a: (ev if x[0]=='e' else lv)(rom,int(x[1:]))
