# script fights that allow Run / See Ya (formation byte C2:9151 -> FA1E, low 2 bits, 3 = no run) and what the event does right after
import sys, os
sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
os.chdir('C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
import ctx, smrpg_events as E
sys.stdout.reconfigure(encoding='utf8')
R=ctx.rom
from da import r
FB=0x392AAA; PB=0x39222A
def pack(p):
    a,b,c,h=r[PB+4*p:PB+4*p+4]
    return [a|(h&1)<<8,b|(h>>1&1)<<8,c|(h>>2&1)<<8]
def run(f): return r[FB+3*f+2]&3
n=int(sys.argv[1]) if len(sys.argv)>1 else 0
if __name__=='__main__':
    for i in range(4096):
        try: b,s,ops=E.decode_event(R,i)
        except Exception: continue
        for k,o in enumerate(ops):
            l=ctx.line(o)
            if 'Engage in battle' not in l: continue
            t=l.split()[1]
            if t.startswith('4a'):
                p=int(t[2:4],16)|int(t[4:6],16)<<8; p&=0x1ff
                fs=pack(p); rr=[run(f) for f in fs]
                if any(x!=3 for x in rr):
                    print('ev',i,k,'pack',p,'forms',fs,'run',rr)
                    for q in ops[k+1:k+1+n]: print('      ',ctx.line(q)[:120])
            else:
                print('ev',i,k,'pack from $700E')
