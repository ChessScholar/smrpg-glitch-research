"""replay.py FILE.json [times] [--shot PNG] : replays a hit's exact inputs from its save state with the checks on."""
import sys, json
from lab import *; from checks import *
j = json.load(open(sys.argv[1])); n = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3
for t in range(n):
    e = emu(j['rom']); st = j['state']; e.load(state(j['rom'], int(st) if str(st).isdigit() else st)); w = Watch(e); w.known = "--strict" not in sys.argv
    for b, c in j['log']:
        for _ in range(c): e.step(b); w.step()
    print('replay', t + 1, [h for h in w.hits], info(e)[1], flush=True)
    if '--shot' in sys.argv: shot(e, sys.argv[sys.argv.index('--shot') + 1])
