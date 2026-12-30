# same test with the two values written into the spot itself (7F:7000), to learn whether id 67h works at all
import sys, io, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    from t3 import *
e = emu('JP'); B = 0x17000
for tag, ident, jmp in (('TEST 67h + jump', 0x67, (0x5C, 0x82, 0xF8, 0x7F)), ('CONTROL jump only', None, (0x5C, 0x82, 0xF8, 0x7F))):
    e.load(state('JP', 15)); e.bwram[0x3062] |= 4; e.wram[0x1E00] = 0
    for i, b in enumerate(PAY): e.wram[0x1F882+i] = b
    openswap(e)
    if ident is not None: e.wram[B+1] = ident
    for i, v in enumerate(jmp): e.wram[B+0x10+i] = v
    sw(e, 235); ran = None; print(tag, '| block id', hex(e.wram[0xFB81]), bytes(e.wram[0xFB90:0xFB94]).hex(' '))
    for n in range(4):
        e.step('B', 2)
        for i in range(70):
            e.step('', 1)
            if e.wram[0x1E00] == 0x42: ran = (n+1, i); break
        if ran or e.wram[0xB] != 0xC3: break
    print('  ran (B press, frame)', ran, '| 7E:000C', bytes(e.wram[0xC:0x10]).hex(' '), '|', cpu(e))
