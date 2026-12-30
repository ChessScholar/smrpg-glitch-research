"""Build analysis/tt_targets.lua (target-test data) and pick scratch-persistence test transitions."""
import sys, os, csv, json, re, runpy, collections
sys.path.insert(0, '/smrpg/scripts')
ROM, NAMES, CACHE, OUT = sys.argv[1:5]
sys.argv = ['analyze_events.py', ROM, NAMES, CACHE, '/tmp/ae_tmp']
AE = runpy.run_path('/smrpg/scripts/analyze_events.py')
from smrpg_static import Rom, cell_index, cell_xy, cell_center, neighbours
rom = AE['rom']; T = rom.solid_tiles()
src = open('/smrpg/scripts/regions.py').read().split("# ---------------------------------------------------------------- entrances")[0]
src = src.replace("sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))", "")
src = src.replace("rom = Rom(sys.argv[1], sys.argv[2], sys.argv[3])", "").replace("OUT = sys.argv[4]", "")
g = {'rom': rom, 'OUT': '/tmp/rh_out'}; os.makedirs('/tmp/rh_out', exist_ok=True); exec(compile(src.replace('os.makedirs(OUT, exist_ok=True)', ''), 'rh', 'exec'), g)
flood, wall, floor, can_move, NB, JUMP_UP = g['flood'], g['wall'], g['floor'], g['can_move'], g['NB'], g['JUMP_UP']
evidx = json.load(open('/tmp/ae_tmp/event_index.json'))
ent = collections.defaultdict(list)
for L in range(512):
    for ex in rom.exits(L):
        if ex['type'] == 0 and ex['dest'] < 512:
            ent[ex['dest']].append(cell_index(ex['dx'], ex['dy']))
for w in evidx['warps']:
    if w['level'] < 512:
        ent[w['level']].append(cell_index(w['x'], w['y']))
# checkpoints
ck = {}
for line in open('/smrpg/data/bot/logs/checkpoints.csv'):
    p = line.strip().split(',')
    try: ck.setdefault(int(p[3], 16), []).append((p[0], int(p[4]), int(p[5]), int(p[6])))
    except Exception: pass
G = collections.defaultdict(set)
for L in range(512):
    for ex in rom.exits(L):
        if ex['type'] == 0 and ex['dest'] < 512: G[L].add(ex['dest'])
HOMES = {int(k): v for k, v in evidx['home'].items()}
for w in evidx['warps']:
    for e in w['entries'][:3]:
        for h in HOMES.get(e, []):
            if w['level'] < 512: G[h].add(w['level'])
def dist_from(s):
    d = {s: 0}; q = [s]
    while q:
        a = q.pop(0)
        for b in G[a]:
            if b not in d: d[b] = d[a] + 1; q.append(b)
    return d
DIST = {r: dist_from(r) for r in ck}
targets = list(csv.DictReader(open(os.path.join(OUT, 'clip_targets.csv'))))
pick = {3: 'A', 6: 'B', 15: 'C', 14: 'D', 26: 'E', 46: 'F', 48: 'G', 23: 'H', 40: 'I', 75: 'J', 118: 'K', 10: 'L', 37: 'M'}
out = []
for rank, tid in pick.items():
    t = targets[rank - 1]
    L = int(t['level']); sol = rom.level_solidity(L)
    seeds = ent[L]; R = flood(sol, seeds)
    kind = t['kind']; behind = set(); barrier = []
    if kind.startswith('gate'):
        i = int(re.search(r'mod#(\d+)', t['barrier']).group(1))
        m = rom.solidity_mods(L)[i]
        sol2 = list(sol)
        for c, tt in zip(m['cells'], m['tiles']): sol2[c] = tt
        behind = flood(sol2, seeds) - R
        barrier = [c for c in m['cells'] if wall(sol[c])]
        k = 'gate'
    elif kind.startswith('trigger'):
        i = int(re.search(r'field#(\d+)', t['barrier']).group(1))
        f = rom.fields(L)[2][i]
        fc = [cell_index(f['x'], f['y'])]; cur = fc[0]
        for _ in range(f['width']):
            cur = NB[cur].get('SE' if f['f'] else 'NE')
            if cur is None: break
            fc.append(cur)
        blocked = set(fc); seen = set(); st = [c for c in seeds if 0 <= c < 4193 and c not in blocked and not wall(sol[c])]
        while st:
            a = st.pop()
            if a in seen: continue
            seen.add(a)
            for d, b in NB[a].items():
                if b not in seen and b not in blocked and can_move(sol, a, b, d, JUMP_UP)[0]: st.append(b)
        behind = (R - seen) - blocked
        barrier = fc
        k = 'trigger'
    else:
        seg = t['barrier'].split('||')[0]
        pairs = re.findall(r'\((\d+),(\d+)\)', seg)
        far = cell_index(int(pairs[-1][0]), int(pairs[-1][1]))
        near = cell_index(int(pairs[0][0]), int(pairs[0][1]))
        # component of far among non-R cells
        comp = set(); st = [far]
        while st:
            a = st.pop()
            if a in comp or a in R or wall(sol[a]): continue
            comp.add(a)
            for d, b in NB[a].items():
                if b not in comp and b not in R and (can_move(sol, a, b, d, JUMP_UP)[0] or can_move(sol, b, a, {'SE':'NW','NW':'SE','SW':'NE','NE':'SW'}[d], JUMP_UP)[0]):
                    st.append(b)
        behind = comp
        barrier = [cell_index(int(x), int(y)) for x, y in pairs[1:-1]] or [far]
        k = 'wall'
    exits = [ex for ex in rom.exits(L) if cell_index(ex['x'], ex['y']) in behind]
    fields = [f for f in rom.fields(L)[2] if cell_index(f['x'], f['y']) in behind]
    dest = sorted({ex['dest'] for ex in exits if ex['type'] == 0})
    if exits:
        bc = cell_index(exits[0]['x'], exits[0]['y'])
    elif fields:
        bc = cell_index(fields[0]['x'], fields[0]['y'])
    else:
        bc = sorted(behind)[0]
    bx, by = cell_center(*cell_xy(bc))
    cx = sum(cell_center(*cell_xy(c))[0] for c in barrier) // len(barrier)
    cy = sum(cell_center(*cell_xy(c))[1] for c in barrier) // len(barrier)
    cz = max(floor(sol[c]) for c in barrier)
    # nearest checkpoint
    best = min(((DIST[r].get(L, 99), r, ck[r][0][0]) for r in ck), default=None)
    out.append(dict(id=tid, rank=rank, level=L, name=t['name'], kind=k, ck='ckpt_' + best[2], ckroom=best[1], hops=best[0],
                    target=(cx, cy, cz), base=(bx, by, floor(sol[bc])), behind=sorted(behind), dest=dest,
                    needs=t['needs'], behind_desc=t['behind']))
with open(os.path.join(OUT, 'tt_targets.lua'), 'w') as f:
    f.write('-- generated by make_tt.py: data for tt.lua target tests (ranks refer to clip_targets.csv)\nreturn {\n')
    for o in out:
        f.write('  {id=%r, rank=%d, level=%d, kind=%r, ck=%r, ckroom=%d, hops=%d,\n' % (o['id'], o['rank'], o['level'], o['kind'], o['ck'], o['ckroom'], o['hops']))
        f.write('   name=%s, needs=%s, behind_desc=%s,\n' % (json.dumps(o['name']), json.dumps(o['needs']), json.dumps(o['behind_desc'][:150])))
        f.write('   target={x=%d, y=%d, z=%d}, base={x=%d, y=%d, z=%d},\n' % (*o['target'], *o['base']))
        f.write('   dest={%s},\n' % ', '.join('[%d]=true' % d for d in o['dest']))
        f.write('   behind={%s}},\n' % ','.join(str(c) for c in o['behind']))
    f.write('}\n')
for o in out:
    print(o['id'], 'rank', o['rank'], 'L', o['level'], o['kind'], o['ck'], 'hops', o['hops'], 'target', o['target'], 'base', o['base'], 'behind', len(o['behind']), 'dest', o['dest'], '|', o['name'][:40])
# ---- scratch persistence test: checkpoint -> adjacent room whose entrance closure writes no probe byte
PROBE = [0x7043, 0x7044, 0x7045, 0x7046, 0x7026, 0x7027, 0x70AC, 0x70AD, 0x70C0]
EW = AE['ENTR_WRITES']
cands = []
for r, lst in ck.items():
    tag, x, y, z = lst[0]
    for ex in rom.exits(r):
        if ex['type'] != 0 or ex['dest'] >= 512: continue
        D = ex['dest']
        ks = EW.get(D, set())
        hit = [p for p in PROBE if ('byte', p) in ks or any(('bit', p, b) in ks for b in range(8))]
        er = EW.get(r, set())
        hit2 = [p for p in PROBE if ('byte', p) in er or any(('bit', p, b) in er for b in range(8))]
        ex_px = cell_center(ex['x'], ex['y'])
        d = abs(ex_px[0] - x) + abs(ex_px[1] - y)
        cands.append((len(hit) + len(hit2), d, tag, r, D, ex['idx'], hit, hit2))
cands.sort()
print('\nscratch-test transition candidates (probe writes by dest/src entrance, distance):')
for c in cands[:12]:
    print(c, rom.level_name(c[3])[:35], '->', rom.level_name(c[4])[:35])
