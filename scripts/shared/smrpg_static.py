"""Static decoders for Super Mario RPG (US, unheadered 4 MiB ROM).

Layouts and parsing rules are ported from Lazy Shell's own (decompiled) source:
Model.cs, Level*.cs, Exit.cs, Event.cs, NPC.cs, LevelSolidMods.cs,
SolidityTile.cs, Solidity.cs, ScriptEnums.cs, EventScript.cs, ActionScript.cs,
Interpreter.cs.  File offsets below are ROM file offsets.
"""
import json
import os
import struct

ROM_SIZE = 0x400000

# ---------------------------------------------------------------- tables
EVENT_LENGTHS = [
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 4, 4, 2, 2, 2, 1, 2, 4, 7, 7,
    6, 3, 5, 4, 3, 3, 5, 1, 3, 3, 2, 2, 0, 1, 4, 3, 2, 1, 3, 2, 2, 2, 2, 2, 3, 1, 2, 1, 1, 1,
    1, 1, 3, 1, 1, 1, 4, 3, 3, 2, 1, 1, 3, 5, 6, 1, 3, 3, 1, 1, 1, 1, 1, 1, 2, 2, 1, 1, 2, 2,
    3, 3, 1, 1, 1, 1, 1, 1, 5, 4, 1, 2, 3, 1, 1, 4, 1, 4, 3, 1, 1, 1, 1, 4, 2, 2, 2, 1, 1, 3,
    3, 3, 3, 1, 1, 1, 2, 3, 3, 3, 2, 2, 2, 1, 2, 2, 2, 1, 3, 3, 2, 2, 3, 3, 1, 1, 4, 4, 2, 2,
    2, 2, 3, 4, 2, 2, 2, 2, 3, 3, 1, 1, 3, 2, 4, 1, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 2, 1, 3, 3,
    3, 3, 2, 3, 2, 1, 4, 4, 4, 3, 4, 4, 4, 3, 5, 5, 5, 5, 6, 6, 5, 5, 3, 5, 3, 3, 3, 3, 3, 3,
    2, 3, 3, 3, 1, 1, 1, 1, 5, 1, 1, 1, 1, 0, 1, 1]
EVENT_FD_LENGTHS = [
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 5, 5, 2, 2, 2, 2, 2, 2, 2,
    2, 5, 7, 4, 2, 2, 2, 2, 2, 2, 4, 2, 2, 2, 2, 2, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2,
    2, 2, 2, 4, 2, 2, 2, 2, 4, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 5, 2, 5, 3, 4, 2, 2, 2, 3, 3,
    5, 5, 3, 2, 2, 2, 3, 4, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 4, 2, 2, 2, 4, 4, 4, 3,
    3, 3, 4, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
ACTION_LENGTHS = [
    1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 2, 1, 1, 2, 5, 5, 16, 16, 16, 2, 1, 5, 3, 3, 3, 7, 3, 3, 3, 3, 2, 3, 1, 1, 1, 1, 6, 6,
    5, 3, 5, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1,
    2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 2,
    2, 2, 1, 1, 1, 1, 2, 3, 3, 3, 2, 2, 2, 1, 2, 2, 2, 1, 3, 3, 2, 2, 3, 3, 1, 1, 4, 4, 2, 2,
    2, 2, 3, 4, 2, 2, 2, 2, 3, 3, 1, 1, 3, 2, 4, 1, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 2, 1, 3, 1,
    3, 3, 2, 1, 2, 1, 4, 4, 4, 3, 4, 4, 4, 3, 5, 5, 5, 5, 6, 6, 5, 5, 3, 5, 3, 3, 3, 3, 3, 3,
    2, 3, 3, 3, 1, 1, 1, 1, 5, 1, 1, 1, 1, 0, 1, 1]
ACTION_FD_LENGTHS = [
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 5, 2, 2, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 8, 8, 7, 5, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 5, 7, 5, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 3,
    3, 3, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
assert len(EVENT_LENGTHS) == len(EVENT_FD_LENGTHS) == len(ACTION_LENGTHS) == len(ACTION_FD_LENGTHS) == 256

# special fixed-length locked action queues (EventScript.ParseScript)
EVENT_SPECIAL = {(470, 161): 107, (1837, 34): 59, (1839, 34): 60, (3329, 52): 135, (3729, 964): 81}

EVENT_BANKS = [(0x1E0000, 0, 1536), (0x1F0000, 1536, 1536), (0x200000, 3072, 1024)]
ACTION_BANK = 0x210000
SOLID_TILE_TABLE = 0x3DC000
LEVEL_MAP_OF_LEVEL = 0x1D0040   # + 18*level
LEVEL_MAPS = 0x1D2440           # + 15*map, byte 9 = solidity map
EXIT_PTRS, EXIT_BANK = 0x1D2D64, 0x1D0000
FIELD_PTRS, FIELD_BANK = 0x20E000, 0x200000
NPC_PTRS, NPC_BANK = 0x148000, 0x140000
SMOD_PTRS, SMOD_BANK = 0x1D8DB0, 0x1D0000
SOLID_MAP_BANKS = (0x1B0000, 0x1D0000)
SOLID_MAP_SIZE = 8386            # 4193 cells: 65 rows of 33 + 64 rows of 32, interleaved
N_LEVELS = 512

DIRS = ["E", "SE", "S", "SW", "W", "NW", "N", "NE"]


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


# ------------------------------------------------------------ geometry
def cell_index(x, y):
    """Lazy Shell orth coords (x 0..32, y 0..127) -> solidity map cell index."""
    return 65 * (y // 2) + (33 if y % 2 else 0) + x


def cell_xy(i):
    r, k = divmod(i, 65)
    return (k, 2 * r) if k < 33 else (k - 33, 2 * r + 1)


def cell_pixel(x, y):
    """Top-left of the cell's 32x16 diamond box in level pixels (z = 0)."""
    return x * 32 + 16 * (y & 1) - 16, y * 8 - 8


def cell_center(x, y):
    px, py = cell_pixel(x, y)
    return px + 16, py + 8


def neighbours(i):
    """Four iso-axis neighbours of a cell: SE (+16,+8), SW (-16,+8), NW, NE."""
    x, y = cell_xy(i)
    out = {}
    # in orth coords: SE = (x + (y&1), y+1), SW = (x - 1 + (y&1), y+1), NE = (x + (y&1), y-1), NW = (x-1+(y&1), y-1)
    o = y & 1
    for name, (dx, dy) in (("SE", (o, 1)), ("SW", (o - 1, 1)), ("NE", (o, -1)), ("NW", (o - 1, -1))):
        nx, ny = x + dx, y + dy
        if 0 <= ny < 129 and 0 <= nx < (33 if ny % 2 == 0 else 32):
            j = cell_index(nx, ny)
            if 0 <= j < 4193:
                out[name] = j
    return out


# ------------------------------------------------------------ ROM model
class Rom:
    def __init__(self, path, names_path=None, cache_dir=None):
        self.b = open(path, 'rb').read()
        if len(self.b) == ROM_SIZE + 512:
            self.b = self.b[512:]
        assert len(self.b) == ROM_SIZE, len(self.b)
        self.names = json.load(open(names_path)) if names_path else {}
        self.cache_dir = cache_dir
        self._smaps = None
        self._tiles = None

    def level_name(self, n):
        L = self.names.get('LevelNames', [])
        return L[n] if n < len(L) else f'level {n}'

    # ---- levels
    def level_map(self, n):
        return self.b[n * 18 + LEVEL_MAP_OF_LEVEL]

    def solidity_map_index(self, n):
        return self.b[LEVEL_MAPS + self.level_map(n) * 15 + 9]

    def _span(self, ptrs, bank, n):
        s = u16(self.b, ptrs + 2 * n)
        e = 0 if n == 511 else u16(self.b, ptrs + 2 * n + 2)
        return (bank + s, bank + e) if s < e else (None, None)

    def exits(self, n):
        s, e = self._span(EXIT_PTRS, EXIT_BANK, n)
        out = []
        o = s
        while s is not None and o < e:
            b = self.b
            dest = u16(b, o) & 0x1FF
            b1 = b[o + 1]
            etype = (b1 & 0x60) >> 6
            wide = bool(b1 & 0x80)
            ex = dict(kind='exit', idx=len(out), dest=dest, msg=bool(b1 & 8), type=etype,
                      x=b[o + 2] & 0x7F, xh=bool(b[o + 2] & 0x80), y=b[o + 3] & 0x7F, yh=bool(b[o + 3] & 0x80),
                      z=b[o + 4] & 0x1F, h=(b[o + 4] & 0xF0) >> 5, width=0, f=0, off=o)
            p = o + 5
            if etype == 0:
                ex.update(dx=b[p] & 0x7F, dxb7=bool(b[p] & 0x80), dy=b[p + 1] & 0x7F, dyb7=bool(b[p + 1] & 0x80),
                          dz=b[p + 2] & 0x1F, dface=(b[p + 2] & 0xF0) >> 5)
                p += 3
            else:
                ex['dest'] = dest & 0xFF  # world map location
            if wide:
                ex['width'] = b[p] & 0x0F
                ex['f'] = b[p] >> 7
                p += 1
            out.append(ex)
            o = p
        return out

    def fields(self, n):
        """Event fields (trigger tiles) + header (music, entrance event)."""
        s, e = self._span(FIELD_PTRS, FIELD_BANK, n)
        if s is None:
            return None, None, []
        b = self.b
        music, entrance = b[s], u16(b, s + 1)
        out = []
        o = s + 3
        while o < e:
            wide = bool(b[o + 1] & 0x80)
            f = dict(kind='field', idx=len(out), event=u16(b, o) & 0xFFF,
                     x=b[o + 2] & 0x7F, xh=bool(b[o + 2] & 0x80), y=b[o + 3] & 0x7F, yh=bool(b[o + 3] & 0x80),
                     z=b[o + 4] & 0x1F, h=(b[o + 4] & 0xF0) >> 5, width=0, f=0, off=o)
            o += 5
            if wide:
                f['width'] = b[o] & 0x0F
                f['f'] = b[o] >> 7
                o += 1
            out.append(f)
        return music, entrance, out

    def npcs(self, n):
        s, e = self._span(NPC_PTRS, NPC_BANK, n)
        out = []
        if s is None:
            return out
        b = self.b
        o = s + 1  # partition byte
        while o < e:
            b0 = b[o]
            clones = b0 & 0x0F
            engage = (b0 & 0x30) >> 4
            npc_id = (u16(b, o + 3) & 0xFFF) >> 2
            movement = (u16(b, o + 4) & 0x3FF0) >> 4
            t = u16(b, o + 6)
            ev_or_pack = (t & 0xFF) if engage == 2 else (t & 0xFFF)
            trig = min((b[o + 7] & 0xF0) >> 4, 12)

            def inst(p, base_off):
                pb = b[p]
                if engage == 0:
                    pa, pbv, pc = pb & 7, (pb & 0xE0) >> 5, (pb & 0x18) >> 3
                elif engage == 1:
                    pa, pbv, pc = pb, 0, 0
                else:
                    pa, pbv, pc = pb & 0xF, (pb & 0xF0) >> 4, 0
                return dict(pa=pa, pb=pbv, pc=pc, x=b[p + 1] & 0x7F, xb7=bool(b[p + 1] & 0x80),
                            y=b[p + 2] & 0x7F, yb7=bool(b[p + 2] & 0x80), z=b[p + 3] & 0x1F,
                            f=(b[p + 3] & 0xF0) >> 5)
            insts = [inst(o + 8, 0)] + [inst(o + 12 + 4 * k, 0) for k in range(clones)]
            for k, it in enumerate(insts):
                if engage == 0:
                    it['event'] = ev_or_pack + it['pb']
                    it['action'] = movement + it['pc']
                elif engage == 1:
                    it['event'] = ev_or_pack
                    it['action'] = movement
                else:
                    it['pack'] = ev_or_pack + it['pb']
                    it['action'] = movement + it['pa']
            out.append(dict(kind='npc', idx=len(out), engage=engage, trigger=trig, npc_id=npc_id,
                            movement=movement, base=ev_or_pack, instances=insts, off=o))
            o += 12 + 4 * clones
        return out

    def solidity_mods(self, n):
        s, e = self._span(SMOD_PTRS, SMOD_BANK, n)
        out = []
        o = s
        b = self.b
        while s is not None and o < e:
            x = b[o] & 0x7F
            b0b7 = bool(b[o] & 0x80)
            y = b[o + 1] & 0x7F
            single = bool(b[o + 1] & 0x80)
            o += 2
            if single:
                w = h = 1
            else:
                w, h = (b[o] & 0xF) + 1, (b[o] >> 4) + 1
                o += 1
            tiles = []
            i = 0
            upper = 0
            while len(tiles) < w * h:
                if i % 5 == 0:
                    upper = b[o]
                else:
                    tiles.append(b[o] | (((upper >> ((i % 5 - 1) * 2)) & 3) << 8))
                o += 1
                i += 1
            start = cell_index(x, y)
            cells = []
            for r in range(h):
                for c in range(w):
                    cells.append(start + r * 32 + c * 33)
            out.append(dict(idx=len(out), x=x, y=y, w=w, h=h, b0b7=b0b7, tiles=tiles, cells=cells))
        return out

    # ---- solidity tiles
    def solid_tiles(self):
        if self._tiles is None:
            T = []
            for i in range(1024):
                o = SOLID_TILE_TABLE + 6 * i
                b = self.b[o:o + 6]
                stairs = {0x90: 1, 0xB0: 2}.get(b[2] & 0xF0, 0)
                t = dict(
                    base=b[0] & 0xF, conv_fast=bool(b[0] & 0x10), conv=bool(b[0] & 0x20), half=bool(b[0] & 0x40),
                    solid=bool(b[0] & 0x80), ohz=b[1] & 0xF, edge_nw=bool(b[1] & 0x10), edge_ne=bool(b[1] & 0x20),
                    edge_sw=bool(b[1] & 0x40), edge_se=bool(b[1] & 0x80), ohh=b[2] & 0xF, stairs=stairs,
                    q_n=bool(b[3] & 1), q_w=bool(b[3] & 2), q_e=bool(b[3] & 4), q_s=bool(b[3] & 8),
                    p3_edge=bool(b[3] & 0x10), p3_above=bool(b[3] & 0x20), p3_tile=bool(b[3] & 0x40),
                    q_flag=bool(b[3] & 0x80), water=b[4] & 0xF, special={0x10: 1, 0x80: 2}.get(b[4] & 0xF0, 0),
                    door=(b[5] & 0xE0) >> 5, raw=b.hex())
                t['floor_px'] = t['base'] * 16 + (8 if t['half'] else 0)
                T.append(t)
            self._tiles = T
        return self._tiles

    # ---- solidity maps (Lunar Compress format 3 via emulated DLL, cached)
    def solidity_maps(self, dll_path=None):
        if self._smaps is not None:
            return self._smaps
        cache = os.path.join(self.cache_dir, 'solidity_maps.bin') if self.cache_dir else None
        if cache and os.path.exists(cache):
            raw = open(cache, 'rb').read()
            self._smaps = [raw[i * SOLID_MAP_SIZE:(i + 1) * SOLID_MAP_SIZE] for i in range(len(raw) // SOLID_MAP_SIZE)]
            return self._smaps
        from lunar_emu import LunarEmu
        emu = LunarEmu(dll_path)
        maps = []
        for i in range(120):
            j = i * 2
            bank = None
            for k in range(SOLID_MAP_BANKS[0], SOLID_MAP_BANKS[1], 0x10000):
                t = u16(self.b, k)
                if j >= t:
                    j -= t
                    continue
                bank = k
                break
            ptr = u16(self.b, bank + j)
            n, out = emu.decompress(self.b, bank + ptr + 1, SOLID_MAP_SIZE)
            maps.append(out[:SOLID_MAP_SIZE])
        if cache:
            open(cache, 'wb').write(b''.join(maps))
        self._smaps = maps
        return maps

    def level_solidity(self, n, dll_path=None):
        m = self.solidity_maps(dll_path)[self.solidity_map_index(n)]
        return [u16(m, 2 * i) for i in range(4193)]

    # ---- scripts
    def event_bounds(self, ev):
        for base, first, count in EVENT_BANKS:
            if first <= ev < first + count:
                k = ev - first
                s = u16(self.b, base + 2 * k)
                if ev in (1535, 3071):
                    ln = 0x10000 - s
                    p = base + 0xFFFF
                    while self.b[p] == 0xFF:
                        ln -= 1
                        p -= 1
                elif ev == 4095:
                    ln = 0xE000 - s
                    p = base + 0xDFFF
                    while self.b[p] == 0xFF:
                        ln -= 1
                        p -= 1
                else:
                    ln = u16(self.b, base + 2 * k + 2) - s
                return base, base + s, ln
        raise ValueError(ev)

    def action_bounds(self, a):
        s = u16(self.b, ACTION_BANK + 2 * a)
        if a == 1023:
            ln = 0xC000 - s
            p = ACTION_BANK + 0xBFFF
            while self.b[p] == 0xFF:
                ln -= 1
                p -= 1
        else:
            ln = u16(self.b, ACTION_BANK + 2 * a + 2) - s
        return ACTION_BANK, ACTION_BANK + s, ln


def event_cmd_length(op, p1, script, off):
    ln = EVENT_LENGTHS[op]
    if ln == 0 and op > 47:
        ln = EVENT_FD_LENGTHS[p1]
    if ln == 0 and op <= 47 and p1 >= 242:
        if 246 <= p1 <= 255:
            ln = 2
        elif p1 in (242, 243, 244, 245):
            ln = 4
    if ln == 0:
        if p1 in (240, 241):
            ln = 3
        else:
            ln = 2 + (p1 & 0x7F)
    if op <= 47 and p1 in (240, 241) and ln == 3:
        b2 = script[off + 2] if off + 2 < len(script) else 0
        ln += (b2 & 0x3F) if b2 & 0x80 else (b2 & 0x7F)
    return ln


def action_cmd_length(op, p1):
    ln = ACTION_FD_LENGTHS[p1] if op == 0xFD else ACTION_LENGTHS[op]
    if ln == 0:
        raise ValueError('invalid action length')
    return ln


def parse_event(rom, ev):
    """-> (bank_base, start_offset, [ (file_offset, bytes) ... ], exact_boundary)"""
    base, start, ln = rom.event_bounds(ev)
    script = rom.b[start:start + ln]
    cmds = []
    off = 0
    while off < ln:
        if (ev, off) in EVENT_SPECIAL:
            n = EVENT_SPECIAL[(ev, off)]
        else:
            op = script[off]
            p1 = script[off + 1] if off + 1 < ln else 0
            n = event_cmd_length(op, p1, script, off)
        cmds.append((start + off, script[off:off + n]))
        off += n
    return base, start, cmds, off == ln


def parse_action_bytes(data, start):
    cmds = []
    off = 0
    while off < len(data):
        op = data[off]
        p1 = data[off + 1] if off + 1 < len(data) else 0
        n = action_cmd_length(op, p1)
        cmds.append((start + off, data[off:off + n]))
        off += n
    return cmds, off == len(data)


def parse_action(rom, a):
    base, start, ln = rom.action_bounds(a)
    cmds, exact = parse_action_bytes(rom.b[start:start + ln], start)
    return base, start, cmds, exact


def embedded_queue(cmd):
    """Object command (op <= 0x2F): return (queue_bytes, queue_start_index_in_cmd) or None."""
    op, p1 = cmd[0], cmd[1] if len(cmd) > 1 else 0
    if op > 0x2F:
        return None
    if p1 in (0xF0, 0xF1):
        return cmd[3:], 3
    if p1 < 0xF0:
        return cmd[2:2 + (p1 & 0x7F)], 2
    return None
