"""rx.py : minimal headless libretro frontend (ctypes) for the Snes9x core, for fast SMRPG searches.
Works with snes9x_libretro.dll (Windows) or .so (Linux). No video/audio output.
"""
import ctypes as C, os, sys

RETRO_MEMORY_SAVE_RAM, RETRO_MEMORY_SYSTEM_RAM = 0, 2
BTN = {"B": 0, "Y": 1, "E": 2, "S": 3, "U": 4, "D": 5, "L": 6, "R": 7, "A": 8, "X": 9, "l": 10, "r": 11}

class GameInfo(C.Structure):
    _fields_ = [("path", C.c_char_p), ("data", C.c_void_p), ("size", C.c_size_t), ("meta", C.c_char_p)]

class MemDesc(C.Structure):
    _fields_ = [("flags", C.c_uint64), ("ptr", C.c_void_p), ("offset", C.c_size_t), ("start", C.c_size_t),
                ("select", C.c_size_t), ("disconnect", C.c_size_t), ("len", C.c_size_t), ("addrspace", C.c_char_p)]

class MemMap(C.Structure):
    _fields_ = [("descriptors", C.POINTER(MemDesc)), ("num", C.c_uint)]

ENV_CB = C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p)
VIDEO_CB = C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t)
AUDIO_CB = C.CFUNCTYPE(None, C.c_int16, C.c_int16)
AUDIOB_CB = C.CFUNCTYPE(C.c_size_t, C.c_void_p, C.c_size_t)
POLL_CB = C.CFUNCTYPE(None)
STATE_CB = C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)

class Emu:
    def __init__(self, core, rom, sysdir=None):
        self.lib = C.CDLL(core)
        self.mask = 0
        self.maps = []
        self._dir = (sysdir or os.path.dirname(os.path.abspath(rom))).encode()
        self._dirbuf = C.c_char_p(self._dir)
        def env(cmd, data):
            cmd &= 0xFFFF
            if cmd == 9 or cmd == 31:   # GET_SYSTEM_DIRECTORY / GET_SAVE_DIRECTORY
                C.cast(data, C.POINTER(C.c_char_p))[0] = self._dir; return True
            if cmd == 10: self.pixfmt = C.cast(data, C.POINTER(C.c_int))[0]; return True   # SET_PIXEL_FORMAT
            if cmd == 47: C.cast(data, C.POINTER(C.c_int))[0] = (1 if self.grab else 0) | 2; return True   # no drawing unless a picture is wanted
            if cmd == 3: C.cast(data, C.POINTER(C.c_bool))[0] = True; return True  # GET_CAN_DUPE
            if cmd == 36:               # SET_MEMORY_MAPS
                mm = C.cast(data, C.POINTER(MemMap))[0]
                for i in range(mm.num):
                    d = mm.descriptors[i]
                    if d.ptr: self.maps.append((d.start, d.len, d.ptr, d.offset, d.select))
                return True
            return False
        self.grab = False; self.last = None; self.pixfmt = 0
        def video(data, w, h, pitch):
            if self.grab and data: self.last = (C.string_at(data, pitch * h), w, h, pitch)
        self._cbs = [ENV_CB(env), VIDEO_CB(video), AUDIO_CB(lambda *a: None),
                     AUDIOB_CB(lambda d, n: n), POLL_CB(lambda: None), STATE_CB(self._state)]
        L = self.lib
        L.retro_set_environment(self._cbs[0])
        L.retro_init()
        L.retro_set_video_refresh(self._cbs[1]); L.retro_set_audio_sample(self._cbs[2])
        L.retro_set_audio_sample_batch(self._cbs[3]); L.retro_set_input_poll(self._cbs[4]); L.retro_set_input_state(self._cbs[5])
        self._rom = open(rom, "rb").read()
        self._rombuf = C.create_string_buffer(self._rom, len(self._rom))
        gi = GameInfo(rom.encode(), C.cast(self._rombuf, C.c_void_p), len(self._rom), None)
        L.retro_load_game.restype = C.c_bool
        if not L.retro_load_game(C.byref(gi)): raise RuntimeError("load_game failed")
        L.retro_get_memory_data.restype = C.c_void_p; L.retro_get_memory_size.restype = C.c_size_t
        L.retro_serialize_size.restype = C.c_size_t; L.retro_serialize.restype = C.c_bool; L.retro_unserialize.restype = C.c_bool
        self.frame = 0
        self._bind_ram()

    def _state(self, port, device, index, bid):
        return 1 if (port == 0 and device == 1 and (self.mask >> bid) & 1) else 0

    def _bind_ram(self):
        L = self.lib
        def arr(mid):
            p, n = L.retro_get_memory_data(mid), L.retro_get_memory_size(mid)
            return (C.c_ubyte * n).from_address(p) if p and n else None
        self.wram = arr(RETRO_MEMORY_SYSTEM_RAM)
        self.bwram = arr(RETRO_MEMORY_SAVE_RAM)
        self.iram = None
        for start, ln, ptr, off, sel in self.maps:      # SA-1 I-RAM at $3000-$37FF
            if start == 0x3000:   # descriptor points at Snes9x FillRAM; SA-1 I-RAM sits at +0x3000
                self.iram = (C.c_ubyte * 0x800).from_address(ptr + off + 0x3000); break
        if self.iram is None:
            # Newer Snes9x builds (e.g. the Windows DLL) send no memory maps. CMemory keeps the ROM
            # pointer right after RAM[] / VRAM[]; FillRAM = ROM - 0x8000, SA-1 I-RAM = FillRAM + 0x3000.
            import struct
            head = self._rom[:16]
            wr, vr = L.retro_get_memory_data(2), L.retro_get_memory_data(3)
            blob = C.string_at(wr + 0x20000, 0x60) + C.string_at(vr + 0x10000, 0x200)
            hi = {wr >> 32, vr >> 32, (L.retro_get_memory_data(0) or 0) >> 32}
            for i in range(0, len(blob) - 7, 8):
                v = struct.unpack_from('<Q', blob, i)[0]
                if v and (v >> 32) in hi and C.string_at(v, 16) == head:
                    self.iram = (C.c_ubyte * 0x800).from_address(v - 0x5000); break
        if self.iram is None: raise RuntimeError('SA-1 I-RAM not found')

    def step(self, buttons="", n=1):
        m = 0
        for ch in buttons: m |= 1 << BTN[ch]
        self.mask = m
        for _ in range(n):
            self.lib.retro_run(); self.frame += 1

    def save(self):
        n = self._n = getattr(self,'_n',0) or self.lib.retro_serialize_size(); b = C.create_string_buffer(n)
        if not self.lib.retro_serialize(b, n): raise RuntimeError("serialize failed")
        return (b, self.frame)

    def load(self, st):
        raw, fr = st
        b = C.create_string_buffer(raw, len(raw)) if isinstance(raw, bytes) else raw
        if not self.lib.retro_unserialize(b, len(raw)): raise RuntimeError("unserialize failed")
        self.frame = fr

    # ---- SMRPG helpers (same addresses as the BizHawk bot's core.lua) ----
    def u16(self, a, b): return a[b] | (a[b + 1] << 8)
    def room(self): return self.u16(self.iram, 0x30)
    def pos(self): return self.u16(self.bwram, 0x2000) >> 4, self.u16(self.bwram, 0x2002) >> 4, self.u16(self.bwram, 0x2004) >> 4
    def setpos(self, x, y, z):
        for o, v in ((0, x * 16), (2, y * 16), (4, z * 16)): self.bwram[0x2000 + o] = v & 0xFF; self.bwram[0x2001 + o] = v >> 8
    def ev(self, a): return self.bwram[a - 0x7000 + 0x3000]
    def flag(self, a, bit): return (self.ev(a) >> bit) & 1
    def var(self, a): return self.u16(self.bwram, a - 0x7000 + 0x3000)
    def in_battle(self): return self.iram[0x42] == 1 and self.iram[0x60] == 1


def press(e, b, hold=2, rel=20):
    e.step(b, hold); e.step('', rel)

def controllable(e):
    if e.in_battle(): return False
    st = e.save()
    e.step('', 8); nx, ny, _ = e.pos(); ok = False
    for d in "RLUD":
        e.load(st); e.step(d, 8); a, b, _ = e.pos()
        if abs(a - nx) + abs(b - ny) >= 3: ok = True; break
    e.load(st)
    return ok

def boot_checkpoint(e, srm):
    """Same method as the bot's ckpt.lua: power on, put the .srm into BW-RAM, mash A/Start until Mario moves."""
    for i, b in enumerate(srm[:len(e.bwram)]): e.bwram[i] = b
    e.lib.retro_reset(); e.frame = 0
    e.step('', 30)
    for i in range(1, 501):
        press(e, 'S' if (i % 3 == 0 and i < 12) else 'A', 2, 40)
        if i % 4 == 0 and e.room() != 0 and controllable(e): return True
    return False


def screenshot(e, path):
    e.grab = True; e.step('', 1); e.grab = False
    raw, w, h, pitch = e.last
    from PIL import Image
    img = Image.new('RGB', (w, h)); px = img.load()
    for y in range(h):
        for x in range(w):
            if e.pixfmt == 1:   # XRGB8888
                o = y * pitch + 4 * x; px[x, y] = (raw[o+2], raw[o+1], raw[o])
            else:               # RGB565
                o = y * pitch + 2 * x; v = raw[o] | (raw[o+1] << 8)
                px[x, y] = (((v >> 11) & 31) << 3, ((v >> 5) & 63) << 2, (v & 31) << 3)
    img.save(path)


def settle(e, maxtries=120):
    for i in range(maxtries):
        if controllable(e): return True
        press(e, 'A', 2, 26)
    return False
