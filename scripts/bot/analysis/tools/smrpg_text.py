"""SMRPG (US) dialogue decoder, from Lazy Shell's Dialogue/DTE/TextHelper code."""
import json, os, struct
_HERE = os.path.dirname(os.path.abspath(__file__))
_KP = [os.path.join(_HERE, 'keystrokes.json'), os.path.join(_HERE, '..', 'out', 'ref', 'keystrokes.json')]
KEY = json.load(open(next(p for p in _KP if os.path.exists(p))))   # Lazy Shell's Lists.Keystrokes
CTRL = {0: '', 1: '\n', 2: '\n', 3: '\n\n', 4: '\n\n', 5: ' ', 6: '', 7: '[opt]', 8: '  ', 9: '   ', 10: '    ', 12: '', 26: '[item]', 36: '[heart]'}
def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def dte(rom, i):
    p = u16(rom, 0x249000 + 2 * i) + 0x249100
    s = []
    while rom[p] not in (0, 6):
        s.append(rom[p]); p += 1
    return bytes(s)
def dialog_offset(rom, idx):
    short = u16(rom, 0x37E000 + 2 * idx)
    if idx >= 3072:
        bank = 0x240000; hdr = u16(rom, bank + (((idx - 3072) >> 8) & 0xFE))
    elif idx >= 2048:
        bank = 0x230000; hdr = u16(rom, bank + (((idx - 2048) >> 8) & 0xFE))
    else:
        bank = 0x220000; hdr = u16(rom, bank + ((idx >> 8) & 0xFE))
    return bank + short + hdr
def decode_bytes(rom, bs):
    out = []
    i = 0
    while i < len(bs):
        c = bs[i]
        if 0x0E <= c <= 0x19:
            out.append(decode_bytes(rom, dte(rom, c - 0x0E)))
        elif c in (11,):
            out.append(' ' * bs[i + 1]); i += 1
        elif c in (13, 28):
            out.append('[%d:%d]' % (c, bs[i + 1])); i += 1
        elif c in CTRL:
            out.append(CTRL[c])
        elif c < len(KEY) and KEY[c]:
            out.append(KEY[c])
        else:
            out.append('[%02X]' % c)
        i += 1
    return ''.join(out)
def dialog(rom, idx):
    o = dialog_offset(rom, idx)
    bs = []
    while True:
        c = rom[o]
        bs.append(c)
        if c in (0, 6): break
        if c in (11, 13, 28):
            o += 1; bs.append(rom[o])
        o += 1
    return decode_bytes(rom, bytes(bs))
if __name__ == '__main__':
    import sys
    rom = open(sys.argv[1], 'rb').read()
    for a in sys.argv[2:]:
        print(a, repr(dialog(rom, int(a))))
