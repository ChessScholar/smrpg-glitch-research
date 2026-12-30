# Stops the untouched Snes9x core after N main-processor instructions of a frame, then its own Reset is called.
# Nothing in game or save memory is touched: only the table of instruction handlers gets a counter in front (like a debugger breakpoint).
from base import *
import struct,zlib
K=C.WinDLL('kernel32'); K.VirtualAlloc.restype=C.c_void_p; K.VirtualAlloc.argtypes=[C.c_void_p,C.c_size_t,C.c_uint,C.c_uint]
K.VirtualProtect.argtypes=[C.c_void_p,C.c_size_t,C.c_uint,C.POINTER(C.c_uint)]
def png(e,path):
    e.grab=True; e.step('',1); e.grab=False; raw,w,h,p=e.last; rows=[]
    for y in range(h):
        r=bytearray(b'\0')
        for x in range(w): v=raw[y*p+2*x]|raw[y*p+2*x+1]<<8; r+=bytes(((v>>11)*255//31,(v>>5&63)*255//63,(v&31)*255//31))
        rows.append(bytes(r))
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
class Hook:
    def __init__(s,e):
        s.e=e; b=s.b=e.lib._handle; tx=(b+0x1000,b+0x1000+0x3145d0)
        # handler tables: runs of 256 or more pointers into the code
        s.tabs=[]
        for va,n in ((0x316000,0x47700),(0x35e000,0x332e8)):
            q=struct.unpack('<%dQ'%(n//8),C.string_at(b+va,n//8*8)); i=0
            while i<len(q):
                j=i
                while j<len(q) and tx[0]<=q[j]<tx[1]: j+=1
                if j-i>=256: s.tabs.append((va+8*i,j-i))
                i=max(j,i+1)
    def findcpu(s):   # CPU block right after a frame: Flags, Cycles, PrevCycles, V_Counter=225
        d=C.string_at(s.b+0x3c1000,0x194100); r=[]
        for o in range(0,len(d)-24,4):
            f,c,p,v=struct.unpack_from('<Iiii',d,o)
            if v==225 and f&0x10 and f<0x1000 and 0<=c<1400: r.append((o+0x3c1000,f,c,p,v))
        return r
    def install(s,cpu,tabs):
        s.cpu=cpu; s.cnt=[]
        for va,n in tabs:
            c=K.VirtualAlloc(None,0x20000,0x3000,0x40); s.cnt.append(C.c_int32.from_address(c)); s.cnt[-1].value=0
            o=C.c_uint(); assert K.VirtualProtect(s.b+va,8*n,4,C.byref(o)); t=(C.c_uint64*n).from_address(s.b+va); at=c+64
            for i in range(n):
                code=b'\x48\xb8'+struct.pack('<Q',c)+b'\xff\x08\x75\x0d\x48\xb8'+struct.pack('<Q',s.b+cpu)+b'\x83\x08\x10\x48\xb8'+struct.pack('<Q',t[i])+b'\xff\xe0'
                C.memmove(at,code,len(code)); t[i]=at; at+=48
    def vc(s): return C.c_int32.from_address(s.b+s.cpu+12).value
