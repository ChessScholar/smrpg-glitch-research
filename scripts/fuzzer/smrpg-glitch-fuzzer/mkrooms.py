"""mkrooms.py ANALYSIS_DIR : allowed room-to-room moves from the ROM's exits and event warps -> rooms.json"""
import json, csv, re, sys, os
from paths import BASE
d = json.load(open(sys.argv[1] + '/level_regions.json')); g = {int(k): set() for k in d}; anywhere = set(); mapdest = set()
for k, v in d.items():
    for x in v['entrances']:
        m = re.match(r'exit L(\d+)', x)
        if m: g.setdefault(int(m[1]), set()).add(int(k))
    for o in v['reachable_objects'] + v['unreachable_objects'] + [c for u in v['unreached_components'] for c in u['contents']]:
        m = re.match(r'exit#\d+->L(\d+)', o)
        if m: g[int(k)].add(int(m[1]))
for r in csv.DictReader(open(sys.argv[1] + '/warps.csv', encoding='utf8')):
    h = [int(x) for x in re.findall(r'\d+', r['home_levels_of_entries'])]; t = int(r['dest_level'])
    if not h: anywhere.add(t)
    for x in h: g.setdefault(x, set()).add(t)
json.dump(dict(moves={k: sorted(v) for k, v in g.items()}, anywhere=sorted(anywhere)), open(os.path.join(BASE, 'rooms.json'), 'w'))
print(len(g), sum(map(len, g.values())), len(anywhere))
