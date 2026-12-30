"""lab.py : shared helpers (load emulator/state, PNG screenshots without PIL, readable status)."""
import pickle, zlib, struct
from rx import *
from paths import *
import os
NAMES = ['Mario', 'Peach', 'Bowser', 'Geno', 'Mallow']
S = 0x1F800                                   # live stat/inventory block in WRAM ($7F:F800)
def emu(tag):
    import ctypes as C; k = C.WinDLL('kernel32'); k.GetCurrentProcess.restype = C.c_void_p
    k.SetPriorityClass.argtypes = [C.c_void_p, C.c_uint32]; k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)      # below normal: other programs come first
    e = Emu(CORE, ROMS[tag], SYS); e.tag = tag; return e
def state(tag, n):
    p = os.path.join(STATES, '%s_%03d.st' % (tag, n)) if isinstance(n, int) else n
    return pickle.load(open(p, 'rb'))
def shot(e, path):
    e.grab = True; e.step('', 1); e.grab = False
    raw, w, h, p = e.last; rows = []
    for y in range(h):
        r = bytearray(b'\0')
        for x in range(w):
            v = raw[y*p+2*x] | raw[y*p+2*x+1] << 8; r += bytes(((v >> 11) << 3, (v >> 5 & 63) << 2, (v & 31) << 3))
        rows.append(bytes(r))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(b''.join(rows))) + ch(b'IEND', b''))
def info(e):
    b = bytes(e.wram[S:S+0xB5]); o = {}
    for k, n in enumerate(NAMES):
        c = b[k*20:k*20+20]; o[n] = 'lv%d hp%d/%d mv%05X' % (c[0], c[1] | c[2] << 8, c[3] | c[4] << 8, int.from_bytes(c[16:20], 'little'))
    return o, 'fp %d/%d coins %d frog %d party %s room %03X menu %02X' % (b[0xB1], b[0xB2], b[0xAF] | b[0xB0] << 8, b[0xB3] | b[0xB4] << 8, list(e.iram[0x33:0x33+min(e.iram[0x32], 5)]), e.room(), e.wram[0xB])
