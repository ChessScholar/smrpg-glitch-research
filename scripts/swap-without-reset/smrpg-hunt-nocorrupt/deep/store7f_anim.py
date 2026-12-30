# store7f: battle animation commands that store through [$EA] (C2:29A6). Uses the real dispatch table C2:0D31 (JMP ($0D31,X) after C2:0C43).
import sys,os,re,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts'))
from da import r
w=lambda a:r[a]|r[a+1]<<8
i=0x20C43; print('dispatch bytes',r[i:i+16].hex())
T=0x20D31
for h in (0x2B47,0x2B70): print('%04X'%h,'opcodes',[hex(k) for k in range(0x100) if w(T+2*k)==h])
wr=[]
for k in range(0x100):
    h=w(T+2*k)
    if not 0x0C00<=h<0x9A00: continue
    b=r[0x20000+h:0x20000+h+0x60]; e=b.find(b'\x4C\x43\x0C'); b=b[:e if e>0 else None]
    if b'\x20\xA6\x29' in b: wr.append((k,h,'STORE' if (b'\x87\xEA' in b or b'\x97\xEA' in b) else 'read'))
print([(hex(a),'%04X'%h,s) for a,h,s in wr])
ST=[a for a,h,s in wr if s=='STORE']
for mode,name in ((2,'7F'),(0xD,'00?'),(0xE,'40?')): pass
# address modes: table C2:2A09
print('modes',['%X:%04X'%(m,w(0x22A09+2*m)) for m in range(14)])
hits=collections.defaultdict(list)
for bank in range(0x40):
    for a in range(bank<<16,(bank<<16)+0xFFFC):
        if r[a] in ST and r[a+1]>>4==2: hits[w(a+2)].append('%06X'%(0xC00000+a))
print('all mode-7F patterns, whole ROM',sum(map(len,hits.values())))
bad=[(k,v) for k,v in sorted(hits.items()) if 0x7000<=k<=0x70FF or 0x7061<=k<=0x7062 or 0xF800<=k]
for k,v in bad: print('%04X'%k,v[:12])
print('banks C2,F5,FA only:')
for k,v in sorted(hits.items()):
    u=[x for x in v if x[:2] in('C2','F5','FA')]
    if u: print('%04X'%k,u[:6],end='; ')
