"""what do the unused slots in ChessScholar's preset files and other .srm files hold? read only"""
import glob,os,sys
from collections import Counter
seen={}
for root in sys.argv[1:]:
    for p in sorted(glob.glob(root+'/**/*',recursive=True)):
        if not p.lower().endswith(('.srm','.sav','.saveram')) or os.path.getsize(p)<0x2000: continue
        b=open(p,'rb').read(); o=[]
        for s in range(4):
            q=b[s*0x800:s*0x800+0x800]; ok=((sum(q[:0x7FC])&0xFFFF)^0xFFFF)==(q[0x7FC]|q[0x7FD]<<8); c=Counter(q[1:0x7FC]).most_common(1)[0]
            o.append('file' if ok and q[0]!=0xFF else 'blank %02X x%d'%c if c[1]>2000 else 'other(first %02X, top %02X x%d, 452=%02X)'%(q[0],c[0],c[1],q[0x452]))
        seen.setdefault((len(b),tuple(o)),[]).append(os.path.relpath(p,root))
for k,v in seen.items(): print(len(v),k,'e.g.',v[:2])
