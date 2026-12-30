"""mkstates.py ROMTAG first last step : boot practice saves (copied into emulated memory only) and store save states."""
import sys, os, glob, pickle, time
from rx import *
from paths import *
tag, a, b, s = sys.argv[1], *map(int, sys.argv[2:5])
import lab; e = lab.emu(tag)
for n in range(a, b, s):
    f = glob.glob(os.path.join(SAVES, '%03d *.srm' % n))[0]
    out = os.path.join(STATES, '%s_%03d.st' % (tag, n))
    if os.path.exists(out): continue
    t = time.time(); ok = boot_checkpoint(e, open(f, 'rb').read())
    if ok:
        e.step('', 60); pickle.dump(e.save(), open(out, 'wb'))
    print(n, 'ok' if ok else 'FAIL', hex(e.room()), e.pos(), e.frame, round(time.time() - t, 1), flush=True)
