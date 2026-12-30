# store7f: which fight / credits / menu interrupt handlers (pointers 306E 3070 3072 3076) does the main-processor code map cover?
import sys,os,re,pickle
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here+'/../scripts')
from da import r
seen,stores,tabs=pickle.load(open(here+'/iram_scpu.pk','rb'))['S-CPU']
s={(k[0] if isinstance(k,tuple) else k) for k in seen}
s={a if a>=0xC00000 else a+0xC00000 for a in s}
miss=[]
for bank in (0,1,2,3,0x3F):
    b=r[bank<<16:(bank+1)<<16]
    for t in (0x306E,0x3070,0x3072,0x3076):
        for op,st in ((b'\xa9',b'\x8d'),(b'\xa2',b'\x8e'),(b'\xa0',b'\x8c')):
            for m in re.finditer(op+b'(..)'+st+bytes([t&255,t>>8]),b,re.S):
                v=m.group(1)[0]|m.group(1)[1]<<8; a=(0xC0+bank)<<16|v
                ok=a in s; src=((0xC0+bank)<<16|m.start()) in s
                print('%02X:%04X sets %04X = %04X'%(0xC0+bank,m.start(),t,v),'walked' if ok else 'NOT WALKED','' if src else '(setter itself not walked)')
                if not ok: miss.append(a)
print('missing',['%06X'%a for a in sorted(set(miss))])
