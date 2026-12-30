# store7f: unpacked sizes of the blocks that FF:A57A unpacks to work RAM (stores FF:A5CB / A61A). Exact copy of FF:A57A-A637 (size only).
import sys,os,re
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here+'/../scripts')
from da import r
b=r[0x3F0000:0x400000]
def size(a):
    n=r[a+6]<<8|r[a+7]; s=a+8; y=0; out=0
    while True:
        f=None
        if y==n: return out,n
        f=r[s+y]; y+=1
        for _ in range(8):
            if f&1:
                if y==n: return out,n
                y+=1; out+=1
            else:
                if y==n: return out,n
                y+=1
                if y==n: return out,n
                c=r[s+y]; y+=1; out+=(c&15)+3
            f>>=1
for c in (0xA9A3,0xAA50,0xAA9F,0xAAB6,0xAACD,0xAAE4):
    w=b[c-22:c]
    # immediates loaded just before the call
    v={}
    for m in re.finditer(b'\xa9(..)\x85(.)',b[c-20:c],re.S): v[m.group(2)[0]]=m.group(1)[0]|m.group(1)[1]<<8
    src=(v[0xA2]&255)<<16|v[0xA0]; dst=(v[0xA5]&255)<<16|v[0xA3]
    a=src-0xC00000; o,n=size(a)
    print('FF:%04X source %06X packed %04X header %s unpacked %04X -> %06X-%06X'%(c,src,n,r[a:a+8].hex(),o,dst,dst+o-1))
