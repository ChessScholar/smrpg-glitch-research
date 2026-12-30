# every place an event number appears as an argument
import sys
from wm import D,home,rom
CALLOPS={0x40:1,0x44:1,0x45:1,0x46:1,0xD0:1,0xD1:1}
def refs(n):
    out=[]
    for i,ops in D.items():
        for o in ops:
            r=bytes.fromhex(o['raw'])+b'\0'*5
            if o['op'] in CALLOPS and (r[1]|r[2]<<8)&0xFFF==n: out.append((i,'%06X'%o['off'],o['raw'],sorted(home.get(i,()))[:4]))
            if r[0]==0xFD and r[1] in (0x46,) and (r[2]|r[3]<<8)&0xFFF==n: out.append((i,'%06X'%o['off'],o['raw']))
            if r[0]==0xFD and r[1]==0x3E and (r[3]|r[4]<<8)&0xFFF==n: out.append((i,'%06X'%o['off'],o['raw']))
            if r[0]==0x3E and (r[2]|r[3]<<8)&0xFFF==n: out.append((i,'%06X'%o['off'],o['raw']))
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        print(a,'home',sorted(home.get(int(a),()))[:8]); [print('   ',*x) for x in refs(int(a))]
