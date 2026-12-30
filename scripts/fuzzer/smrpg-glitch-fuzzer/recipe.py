"""recipe.py ROM : hand-written FP wrap steps, full chain from the plain save state (normal-bot fight, then menu)."""
import sys, json
from lab import *; from checks import *
tag = sys.argv[1]; pre = json.load(open('%s/%s_052h1.json' % (STATES, tag)))['log']
steps = [('X', 90)] + [('D', 20)] * 3 + [('A', 90), ('B', 90), ('U', 20), ('A', 90), ('D', 20), ('D', 20), ('A', 60), ('U', 20), ('A', 60)] + [('A', 60)] * 6
log = pre + [x for b, w in steps for x in ((b, 2), ('', w))]
json.dump(dict(rom=tag, state=52, log=log), open('%s/recipe_%s_052.json' % (OUT, tag), 'w'))
