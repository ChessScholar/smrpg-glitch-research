# every packed block the field and fights can ask for: unpacked size, and where the last byte lands. C0:F7AC has no end check.
import sys; sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/deep')
from store7f_unpack import *
from tables_rooms import room
T={'D6 maps':(0xD6,set()),'DB solidity':(0xDB,set()),'CA pictures':(0xCA,set()),'FB tilesets':(0xFB,set())}
for n in range(511):                            # C0:1B13-1B78, layer record of the room
    p,q=room(n); b=r[q:q+15]
    f=lambda i:b[i]
    for i in (0,1,2,3,4):
        if f(i)!=0xFF: T['CA pictures'][1].add(f(i)+0x48)
    if f(0xB)!=0xFF: T['CA pictures'][1].add(f(0xB))
    T['FB tilesets'][1].add((f(5)&0x7F)+0x20); T['FB tilesets'][1].add((f(6)&0x7F)+0x20); T['FB tilesets'][1].add(f(0xC))
    T['D6 maps'][1].add(f(7)+0x40); T['D6 maps'][1].add(f(8)+0x40); T['D6 maps'][1].add(f(0xD)&0x3F)
    T['DB solidity'][1].add(f(9))
for k in range(16): T['CA pictures'][1].update((0x38+k,0x28+k))   # tile animation sets 03EB / 03EC, C0:2EF6-2F20
for k,(bank,s) in T.items():
    z=[]
    for i in sorted(s):
        try: b,p=ptr(bank,i); o,x,y=unpack(b,p,0x9000); z.append((x,i))
        except Exception as e: z.append((-1,i))
    z.sort(reverse=True); print(k,len(z),'largest',[('%X'%a,'%02X'%i) for a,i in z[:6]],'smallest',[('%X'%a,'%02X'%i) for a,i in z[-3:]])
