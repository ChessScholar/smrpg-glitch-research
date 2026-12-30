# Shared helpers: own copy of the Snes9x core, FF battery memory, BizHawk rows as Snes9x buttons
import sys,os,zipfile,ctypes as C
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(H,'py'))
from rx import *
k=C.WinDLL('kernel32'); k.GetCurrentProcess.restype=C.c_void_p; k.SetPriorityClass.argtypes=[C.c_void_p,C.c_uint32]; k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
MOV=os.environ.get('MOVIE','movie.bk2')   # setting: the movie whose buttons are read
KEYS='UDLRESYBXAlr'   # Up Down Left Right Select Start Y B X A L R
def rows(p=MOV):
    t=zipfile.ZipFile(p).read('Input Log.txt').decode(); out=[]
    for l in t.splitlines():
        if l.startswith('|'):
            f=l.split('|'); out.append((''.join(K for K,c in zip(KEYS,f[2]) if c!='.'), f[1]))
    return out
def new(fill=0xFF):
    e=Emu(os.path.join(H,'snes9x_libretro.dll'),os.path.join(H,'jp.sfc'),os.path.join(H,'sys'))
    e.fill0=bytes(e.bwram[:0x2000])
    if fill is not None: C.memset(C.addressof(e.bwram),fill,len(e.bwram))
    return e
def slot(e,s=0): return bytes(e.bwram[0x800*s:0x800*s+0x800])
