# all presence / trigger commands (F2, F3, F8) for given rooms
import sys, wm, smrpg_events as E
from wm import D,homes
rooms=[int(x,16) for x in sys.argv[1:]]
def scan(ops,name,h):
    for k,o in enumerate(ops):
        r=bytes.fromhex(o['raw'])
        subs=[(r,'')]
        for q in o.get('queue',[]) or []: subs.append((bytes.fromhex(q['raw']),'q'))
        for x,tag in subs:
            if len(x)>=3 and x[0] in (0xF2,0xF3,0xF8):
                rm=x[1]|(x[2]&1)<<8; ob=(x[2]>>1)&0x3F; on=x[2]>>7
                if rm in rooms: print('%s op%d/%d %s%s room %03X obj %02X (#%d) %s | %s'%(name,k,len(ops),'%02X'%x[0],tag,rm,ob,ob-0x14,'ON' if on else 'off' if x[0]!=0xF8 else 'test',h))
for i,ops in D.items(): scan(ops,'ev%d'%i,' '.join(sorted(homes(i))[:6]))
for i in range(1024):
    try: ops=E.decode_action(wm.rom,i)[2]
    except Exception: continue
    scan(ops,'act%d'%i,'')
