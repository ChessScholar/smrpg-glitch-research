"""chain.py HIT.json OUT.json : joins the after-fight inputs to a hit's inputs, so it replays from the plain practice save."""
import json, sys, os
h = json.load(open(sys.argv[1])); a = json.load(open(h['state'].rsplit('.', 1)[0] + '.json'))
json.dump(dict(rom=h['rom'], state=a['start'], hits=h['hits'], log=a['log'] + h['log']), open(sys.argv[2], 'w')); print('plain save', a['start'], 'normal-bot seed', a['seed'], 'frames', sum(n for _, n in a['log']), '+', sum(n for _, n in h['log']))
print(h['pages'], h['bot'], [tuple(x) for x in h['log']][:40])
