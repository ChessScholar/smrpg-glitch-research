# FORCED: party id 67h read from script memory ($7001) and a jump in $7010-13, set in BW-RAM before the menu opens.
# Buttons do the swap with spot 235. Test program sits in the item bag. Controls leave one of the two values alone.
import sys, io, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    from t3 import *
def go(e, ident, jmp, load=15):
    e.load(state('JP', load)); e.bwram[0x3062] |= 4; e.wram[0x1E00] = 0
    for i, b in enumerate(PAY): e.wram[0x1F882+i] = b
    if ident is not None: e.bwram[0x3001] = ident
    if jmp:
        for i, v in enumerate(jmp): e.bwram[0x3010+i] = v
    openswap(e); B = 0x17000
    print('  copy at menu open: +1 %02X  +10..13 %s' % (e.wram[B+1], bytes(e.wram[B+0x10:B+0x14]).hex(' ')), end='')
    print(' | presses', sw(e, 235), 'row', e.wram[0x92A], 'party', party(e))
    print('  member block: +1 %02X  +10..13 %s  +20..23 %s' % (e.wram[0xFB81], bytes(e.wram[0xFB90:0xFB94]).hex(' '), bytes(e.wram[0xFBA0:0xFBA4]).hex(' ')))
    ran = None
    for n in range(4):
        e.step('B', 2)
        for i in range(70):
            e.step('', 1)
            if e.wram[0x1E00] == 0x42: ran = (n+1, i); break
        if ran or e.wram[0xB] != 0xC3: break
    print('  ran', ran, '| jump at 7E:000C', bytes(e.wram[0xC:0x10]).hex(' '), '| 7E:0008', bytes(e.wram[8:0xC]).hex(' '), '|', cpu(e))
e = emu('JP'); J = (0x5C, 0x82, 0xF8, 0x7F)
e.load(state('JP', 15)); print('untouched $7001 =', hex(e.bwram[0x3001]), '$7010..13 =', bytes(e.bwram[0x3010:0x3014]).hex(' '))
print('TEST 67h + jump'); go(e, 0x67, J)
print('CONTROL id untouched'); go(e, None, J)
print('CONTROL jump untouched'); go(e, 0x67, None)
