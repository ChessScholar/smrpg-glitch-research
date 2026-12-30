# what is really in spot 235 (7F:7000) while the swap screen is open, and where live $7000-707F is copied
import sys, io, contextlib
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    from t3 import *
e = emu('JP'); B = 0x17000
def look(tag):
    w = bytes(e.wram); live = bytes(e.bwram[0x3000:0x3080])
    k = live[0x40:0x60]; i = w.find(k); hits = []
    while i >= 0: hits.append('%05X' % (i-0x40)); i = w.find(k, i+1)
    print('%-12s 7F:7000 %s | +10 %s | +20 %s | live $7040-705F found at WRAM %s' % (tag, w[B:B+8].hex(' '), w[B+16:B+20].hex(' '), w[B+32:B+36].hex(' '), hits[:5]))
for n in (15, 9):
    e.load(state('JP', n)); e.bwram[0x3062] |= 4; print('preset', n); look('field')
    openswap(e); look('swap screen')
    print('             $7000 copy equals live:', bytes(e.wram[B:B+0x80]) == bytes(e.bwram[0x3000:0x3080]))
