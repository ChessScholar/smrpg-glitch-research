# scene semaphore bits 7E:E01C-E01F (saved with the game!): who clears, sets and waits, per battle event
from fightout_walk import b,L,src
import collections
w=lambda a:b[a]|b[a+1]<<8
# subroutine map
sub={}
for a in range(0x3A7500,0x3A7900):
    if a in L and b[a]==0x34 and b[a+2]==0x20 and b[a+6]==0x36: sub[a]=('SET',w(a+4)-0xE01C,b[a+8])
    if a in L and b[a]==0x0A and b[a+1]==0x20 and b[a+5] in(0x38,0x39): sub[a]=('WAIT' if b[a+5]==0x39 else 'W38',w(a+3)-0xE01C,b[a+7])
sub[0x3A7531]=('CLEAR',0,0)
res=collections.defaultdict(list)
def own(o):
    s=src(o); 
    while 'EV' not in s and '<-' in s: break
    i=s.rfind('EV '); return s[i:] if i>=0 else s[-40:]
for o in L:
    if (o>>16)==0x3A and b[o]==0x10 and (0x3A0000|w(o+1)) in sub: res[own(o)].append((o,)+sub[0x3A0000|w(o+1)])
print(len(sub),[('%06X'%k,v) for k,v in sub.items()][:4])
bits=lambda x:'%d.%02X'%(x[2],x[3])
for k in sorted(res): 
    v=sorted(res[k]); print(k,'CLEAR',['%06X'%x[0] for x in v if x[1]=='CLEAR'],'SET',sorted({bits(x) for x in v if x[1]=='SET'}),'WAIT',sorted({bits(x) for x in v if x[1][0]=='W'}))
