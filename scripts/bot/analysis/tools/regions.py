"""Per-level walkable-region graph from the ROM solidity maps, and ranked clip targets.

Model (approximate, calibrated on level 177 dt2 data and the door RAM dumps; v2 2026-12-05 after the
Go-Explore triage: partial-quadrant solid tiles are passable, event-1537 trampolines are edges):
  * floor height  = base*16 (+8 if half);  stairs tiles bridge up to +32.
  * full wall     = 'solid' bit with no overhead slab (ohz == ohh == 0), e.g. 0x00FF.
  * overhead slab = [ohz*16, (ohz+ohh)*16] when ohh > 0; acts as a ceiling.
  * Mario: ~10 px tall, jump peak 45 px (61 px off the guard NPC in L177).
  * moves between the 4 iso neighbours; drop any height, rise <= JUMP_UP px.
Usage: python3 -I regions.py ROM NAMES CACHE OUTDIR
"""
import collections
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from smrpg_static import Rom, N_LEVELS, cell_index, cell_xy, cell_center, neighbours  # noqa: E402

JUMP_UP = 40       # px a normal jump can climb (peak 45)
BOOST_UP = 56      # px reachable with a height boost (peak 61 off an NPC)
MARIO_H = 10
OPP = {'SE': 'NW', 'NW': 'SE', 'SW': 'NE', 'NE': 'SW'}

rom = Rom(sys.argv[1], sys.argv[2], sys.argv[3])
OUT = sys.argv[4]
os.makedirs(OUT, exist_ok=True)
T = rom.solid_tiles()


def wall(t):
    """Full wall: 'solid' with no overhead slab, unless the quadrant flag says only some quadrants are solid
    (141 of the 145 solid/no-overhead tile types are such partial tiles, e.g. 0x039A = W+S solid, floor 32)."""
    tt = T[t]
    if not (tt['solid'] and tt['ohz'] == 0 and tt['ohh'] == 0):
        return False
    if tt['q_flag'] and not (tt['q_n'] and tt['q_w'] and tt['q_e'] and tt['q_s']):
        return False
    return True


def floor(t):
    return T[t]['floor_px']


def ceiling(t):
    tt = T[t]
    if tt['ohh'] > 0 and tt['ohz'] > 0:
        c = tt['ohz'] * 16
        return c if c > tt['floor_px'] else None
    return None


def edge_block(t, d):
    tt = T[t]
    return {'NW': tt['edge_nw'], 'NE': tt['edge_ne'], 'SW': tt['edge_sw'], 'SE': tt['edge_se']}[d]


NB = [neighbours(i) for i in range(4193)]


def can_move(sol, a, b, d, limit):
    ta, tb = sol[a], sol[b]
    if wall(tb):
        return False, 'wall'
    if edge_block(ta, d) or edge_block(tb, OPP[d]):
        return False, 'edge'
    ha, hb = floor(ta), floor(tb)
    cb = ceiling(tb)
    if cb is not None and cb - hb < MARIO_H:
        return False, 'ceiling'
    dh = hb - ha
    if dh <= 0:
        return True, ''
    if T[ta]['stairs'] or T[tb]['stairs']:
        if dh <= 32:
            return True, ''
    if dh <= 8 and (T[ta]['half'] or T[tb]['half']):
        return True, ''
    ca = ceiling(ta)
    if ca is not None and ca - ha < dh + MARIO_H:
        return False, 'ceiling'
    if dh <= limit:
        return True, ''
    return False, f'ledge{dh}'


SPRING_UP = 96     # px a trampoline (event 1537: bounce, tap B) can lift Mario
SPRING_R = 4       # diamond steps a trampoline jump can carry him
CUR_SPRINGS = set()


def spring_targets(sol, a):
    out, seen, frontier = [], {a}, [a]
    for _ in range(SPRING_R):
        nxt = []
        for c in frontier:
            for d, b in NB[c].items():
                if b in seen or wall(sol[b]):
                    continue
                seen.add(b)
                nxt.append(b)
                if floor(sol[b]) - floor(sol[a]) <= SPRING_UP:
                    out.append(b)
        frontier = nxt
    return out


def flood(sol, seeds, limit=JUMP_UP):
    seen = set()
    st = [s for s in seeds if 0 <= s < 4193 and not wall(sol[s])]
    while st:
        a = st.pop()
        if a in seen:
            continue
        seen.add(a)
        for d, b in NB[a].items():
            if b not in seen:
                ok, _ = can_move(sol, a, b, d, limit)
                if ok:
                    st.append(b)
        if a in CUR_SPRINGS:
            st.extend(b for b in spring_targets(sol, a) if b not in seen)
    return seen


# ---------------------------------------------------------------- entrances
EXITS = {L: rom.exits(L) for L in range(N_LEVELS)}
FIELDS = {}
ENTR_EV = {}
for L in range(N_LEVELS):
    m, e, f = rom.fields(L)
    FIELDS[L] = f
    ENTR_EV[L] = e
NPCS = {L: rom.npcs(L) for L in range(N_LEVELS)}
SMODS = {L: rom.solidity_mods(L) for L in range(N_LEVELS)}
evidx = json.load(open(os.path.join(OUT, 'event_index.json')))
from smrpg_events import decode_event  # noqa: E402
_EVOPS = {ev: decode_event(rom, ev)[2] for ev in range(4096)}
SPRING_EVS = {1537}
_ch = True
while _ch:
    _ch = False
    for _ev, _ops in _EVOPS.items():
        if _ev not in SPRING_EVS and any(o.get('jump_event') in SPRING_EVS or o.get('call_event') in SPRING_EVS for o in _ops):
            SPRING_EVS.add(_ev)
            _ch = True
SPRINGS = collections.defaultdict(set)
for _L in range(N_LEVELS):
    for _f in FIELDS[_L]:
        if _f['event'] in SPRING_EVS:
            SPRINGS[_L].add(cell_index(_f['x'], _f['y']))
entrances = collections.defaultdict(list)   # L -> [(cell, source)]
for L, exs in EXITS.items():
    for ex in exs:
        if ex['type'] == 0 and ex['dest'] < N_LEVELS:
            entrances[ex['dest']].append((cell_index(ex['dx'], ex['dy']), f'exit L{L}#{ex["idx"]}'))
for w in evidx['warps']:
    if w['level'] < N_LEVELS:
        entrances[w['level']].append((cell_index(w['x'], w['y']), f'event {w["ev"]}' + ('' if w['entrance'] else ' (no entrance event)')))


def obj_cells(L):
    out = []
    for ex in EXITS[L]:
        out.append((cell_index(ex['x'], ex['y']), 'exit', ex['idx'],
                    f"exit#{ex['idx']}->{'L' if ex['type'] == 0 else 'map'}{ex['dest']}"))
    for f in FIELDS[L]:
        out.append((cell_index(f['x'], f['y']), 'field', f['idx'], f"field#{f['idx']} ev{f['event']}"))
    for n in NPCS[L]:
        for k, it in enumerate(n['instances']):
            tag = f"npc#{n['idx']}.{k}" + (f" ev{it['event']}" if 'event' in it else f" pack{it.get('pack')}")
            out.append((cell_index(it['x'], it['y']), 'npc', n['idx'], tag + ('' if n['engage'] != 1 else ' (chest)')))
    return out


def cell_desc(i, sol):
    x, y = cell_xy(i)
    px, py = cell_center(x, y)
    t = sol[i]
    return dict(cell=i, orth=[x, y], px=[px, py], tile=f'{t:#06x}', floor=floor(t), wall=wall(t))


EV_USE = collections.Counter()
for L in range(N_LEVELS):
    for n in NPCS[L]:
        for it in n['instances']:
            if 'event' in it:
                EV_USE[it['event']] += 1
GENERIC = {e for e, c in EV_USE.items() if c >= 15}


def border_cell(i):
    x, y = cell_xy(i)
    return x <= 0 or y <= 1 or y >= 127 or x >= (32 if y % 2 == 0 else 31)


targets = []
level_summary = {}
region_lines = []
for L in range(min(N_LEVELS, 510)):
    if not entrances.get(L):
        continue
    sol = rom.level_solidity(L)
    CUR_SPRINGS.clear()
    CUR_SPRINGS.update(SPRINGS.get(L, ()))
    seeds = [c for c, _ in entrances[L]]
    R = flood(sol, seeds)
    Rb = flood(sol, seeds, BOOST_UP)
    objs = obj_cells(L)
    # unreached walkable components
    U = [i for i in range(4193) if i not in R and not wall(sol[i])]
    comp = {}
    comps = []
    for s in U:
        if s in comp:
            continue
        cid = len(comps)
        stack = [s]
        cells = []
        while stack:
            a = stack.pop()
            if a in comp or a in R or wall(sol[a]):
                continue
            comp[a] = cid
            cells.append(a)
            for d, b in NB[a].items():
                if b not in comp and b not in R:
                    ok, _ = can_move(sol, a, b, d, JUMP_UP)
                    ok2, _ = can_move(sol, b, a, OPP[d], JUMP_UP)
                    if ok or ok2:
                        stack.append(b)
        comps.append(cells)
    comp_objs = collections.defaultdict(list)
    for c, kind, idx, tag in objs:
        if c in comp:
            comp_objs[comp[c]].append(tag)
    reach_objs = [tag for c, kind, idx, tag in objs if c in R]
    # only components that contain something or are big enough to matter
    def useful(tag):
        if tag.startswith(('exit', 'field')) or '(chest)' in tag:
            return True
        if ' ev' in tag:
            return int(tag.split(' ev')[1].split()[0]) not in GENERIC
        return tag.split()[-1].startswith('pack')
    outside = {cid for cid, cells in enumerate(comps) if any(border_cell(c) for c in cells)}
    interesting = {cid for cid, cells in enumerate(comps)
                   if any(useful(t) for t in comp_objs.get(cid, [])) and cid not in outside}

    def value(cid):
        tags = comp_objs.get(cid, [])
        v = 0
        for t in tags:
            v += 3 if t.startswith('exit') else 2 if (t.startswith('field') or '(chest)' in t) else (1 if useful(t) else 0)
        return v

    # (a) opening solidity mods (gates)
    for m in SMODS[L]:
        opened = [c for c, t in zip(m['cells'], m['tiles']) if c < 4193 and wall(sol[c]) and not wall(t)]
        if not opened:
            continue
        sol2 = list(sol)
        for c, t in zip(m['cells'], m['tiles']):
            if c < 4193:
                sol2[c] = t
        R2 = flood(sol2, seeds)
        gained = R2 - R
        gtags = [tag for c, kind, idx, tag in objs if c in gained]
        if not gained:
            continue
        score = 5 + min(sum(3 if t.startswith('exit') else 2 if t.startswith('field') else 1 for t in gtags), 8)
        cd = [cell_desc(c, sol) for c in opened]
        targets.append(dict(cells=[d['orth'] for d in cd], score=score, level=L, name=rom.level_name(L), kind='gate (solidity mod opens it)',
                            barrier=f"mod#{m['idx']} cells " + ' '.join(f"({d['orth'][0]},{d['orth'][1]})" for d in cd),
                            barrier_px=' '.join(f"({d['px'][0]},{d['px'][1]})" for d in cd),
                            behind_cells=len(gained), behind=' ; '.join(gtags[:8]),
                            needs='pass a wall that an event normally opens', ledge_dh=''))
    # (b) thin walls, (c) ledges / ceilings / solid edges between R and unreached components
    cross = collections.defaultdict(list)   # cid -> [(cost, kind, text, px, dh, npc)]
    for a in R:
        for d, b in NB[a].items():
            if b in R:
                continue
            tb = sol[b]
            da = cell_desc(a, sol)
            near_npc = [tag for c2, kind, idx, tag in objs if kind == 'npc' and (c2 == a or c2 in NB[a].values())]
            if wall(tb):
                c = NB[b].get(d)
                if c is None or c in R or wall(sol[c]) or c not in comp or comp[c] not in interesting:
                    continue
                dh = floor(sol[c]) - floor(sol[a])
                db, dc = cell_desc(b, sol), cell_desc(c, sol)
                cost = 0 if dh <= 0 else (1 if dh <= JUMP_UP else 2)
                cross[comp[c]].append((cost, 'thin wall',
                                       f"({da['orth'][0]},{da['orth'][1]})z{da['floor']} -[{db['tile']} @({db['orth'][0]},{db['orth'][1]})]-> ({dc['orth'][0]},{dc['orth'][1]})z{dc['floor']} {d}",
                                       f"({da['px'][0]},{da['px'][1]})->({dc['px'][0]},{dc['px'][1]})", dh, near_npc))
            elif b in comp and comp[b] in interesting:
                ok, why = can_move(sol, a, b, d, JUMP_UP)
                if ok:
                    continue
                dh = floor(tb) - floor(sol[a])
                dbb = cell_desc(b, sol)
                if why.startswith('ledge'):
                    kind = 'ledge'
                    cost = 1 if dh <= BOOST_UP else 3
                else:
                    kind = {'edge': 'solid edge', 'ceiling': 'low ceiling'}.get(why, why)
                    cost = 1
                cross[comp[b]].append((cost, kind,
                                       f"({da['orth'][0]},{da['orth'][1]})z{da['floor']} -> ({dbb['orth'][0]},{dbb['orth'][1]})z{dbb['floor']} {d}",
                                       f"({da['px'][0]},{da['px'][1]})->({dbb['px'][0]},{dbb['px'][1]})", dh, near_npc))
    for cid, lst in cross.items():
        lst.sort(key=lambda t: (t[0], t[4]))
        v = value(cid)
        best = lst[0][0]
        kinds = collections.Counter(t[1] for t in lst)
        npc = any(t[5] for t in lst[:5])
        score = 2 * min(v, 6) + (3 - min(best, 3)) + (1 if len(lst) >= 3 else 0) + (1 if npc and best >= 1 else 0)
        ex = lst[:3]
        import re as _re
        cells = []
        for t in ex:
            for m in _re.finditer(r'\((\d+),(\d+)\)', t[2]):
                cells.append([int(m.group(1)), int(m.group(2))])
        targets.append(dict(cells=cells, score=score, level=L, name=rom.level_name(L),
                            kind=' / '.join(f'{k}x{n}' for k, n in kinds.most_common()),
                            barrier=' || '.join(t[2] for t in ex),
                            barrier_px=' || '.join(t[3] for t in ex),
                            needs={0: 'clip through 1 wall cell (no height change)', 1: 'small height/ceiling/edge obstacle',
                                   2: 'clip + climb', 3: 'large height gap'}[min(best, 3)] +
                            ('; NPC adjacent (possible height boost)' if npc else ''),
                            ledge_dh=min(t[4] for t in lst),
                            behind_cells=len(comps[cid]), behind=' ; '.join(comp_objs.get(cid, [])[:8])))
    # (d) trigger fields that gate progress and could be passed over (Mack-Skip class)
    for f in FIELDS[L]:
        if f['event'] in SPRING_EVS:
            continue   # a trampoline helps; skipping it gains nothing
        base = cell_index(f['x'], f['y'])
        fc = [base] if base < 4193 else []
        cur = base
        for _ in range(f['width']):
            cur = NB[cur].get('SE' if f['f'] else 'NE')
            if cur is None:
                break
            fc.append(cur)
        if not any(c in R for c in fc):
            continue
        blocked = set(fc)
        seen = set()
        st = [c for c in seeds if 0 <= c < 4193 and c not in blocked and not wall(sol[c])]
        while st:
            a = st.pop()
            if a in seen:
                continue
            seen.add(a)
            for d, b in NB[a].items():
                if b not in seen and b not in blocked:
                    ok, _ = can_move(sol, a, b, d, JUMP_UP)
                    if ok:
                        st.append(b)
        lost = [tag for c, kind, idx, tag in objs if c in R and c not in seen and c not in blocked and useful(tag)]
        if not any(t.startswith(('exit', 'field')) for t in lost):
            continue
        fl = max(floor(sol[c]) for c in fc if c < 4193)
        top = (f['z'] + f['h']) * 16 if f['h'] else f['z'] * 16 + 8
        clear = top - fl
        near_npc = sorted({tag for c2, kind, idx, tag in objs if kind == 'npc' and (c2 in blocked or any(c2 in NB[c].values() for c in fc))})
        score = 4 + min(sum(3 if t.startswith('exit') else 2 for t in lost if t.startswith(('exit', 'field'))), 6) + \
            (3 if clear < 45 else (2 if clear < 61 else 0)) + (2 if near_npc else 0)
        dfc = [cell_desc(c, sol) for c in fc]
        targets.append(dict(cells=[d['orth'] for d in dfc], score=score, level=L, name=rom.level_name(L), kind='trigger chokepoint (pass over/around it)',
                            barrier=f"field#{f['idx']} ev{f['event']} cells " + ' '.join(f"({d['orth'][0]},{d['orth'][1]})" for d in dfc) +
                                    f" z{f['z']} h{f['h']} -> top {top}px over floor {fl}px",
                            barrier_px=' '.join(f"({d['px'][0]},{d['px'][1]})" for d in dfc),
                            needs=(f'jump clears it (top {clear}px < 45)' if clear < 45 else
                                   f'needs height boost (top {clear}px)' if clear < 61 else f'too tall ({clear}px)') +
                                  (f"; NPCs on/next to it: {', '.join(near_npc[:3])}" if near_npc else ''),
                            ledge_dh=clear, behind_cells=len(R) - len(seen), behind=' ; '.join(lost[:8])))

    chars = []
    for i in range(4193):
        if wall(sol[i]):
            chars.append('#')
        elif i in R:
            chars.append('.')
        elif i in comp and comp[i] in outside:
            chars.append('v')
        else:
            chars.append('u')
    region_lines.append(f'{L} ' + ''.join(chars))
    level_summary[L] = dict(name=rom.level_name(L), solidity_map=rom.solidity_map_index(L),
                            entrances=[s for _, s in entrances[L]][:12], reach_cells=len(R),
                            unreached_components=[dict(cells=len(c), contents=comp_objs.get(i, [])) for i, c in enumerate(comps)
                                                  if i in interesting],
                            reachable_objects=reach_objs,
                            unreachable_objects=[t for c, k, i, t in objs if c not in R])

targets.sort(key=lambda t: (-t['score'], t['level']))
with open(os.path.join(OUT, 'clip_targets.csv'), 'w', newline='') as f:
    cw = csv.DictWriter(f, fieldnames=['score', 'level', 'name', 'kind', 'barrier', 'barrier_px', 'needs', 'ledge_dh',
                                       'behind_cells', 'behind'], extrasaction='ignore')
    cw.writeheader()
    for t in targets:
        cw.writerow(t)
json.dump(level_summary, open(os.path.join(OUT, 'level_regions.json'), 'w'), indent=1)


def lua_str(x):
    return '"' + str(x).replace('\\', '/').replace('"', "'") + '"'


with open(os.path.join(OUT, 'clip_targets.lua'), 'w') as f:
    f.write('-- generated by regions.py: ranked static clip/skip targets. cells = Lazy Shell orth (x,y); px = cell centres.\n')
    f.write('-- rank order = clip_targets.csv order. level = SA-1 IRAM $0030 room id.\nreturn {\n')
    for k, t in enumerate(targets):
        cells = t.get('cells', [])
        pxs = [list(cell_center(x, y)) for x, y in cells]
        f.write('  {rank=%d, score=%d, level=%d, kind=%s, needs=%s, behind=%s,\n   cells={%s},\n   px={%s}},\n' % (
            k + 1, t['score'], t['level'], lua_str(t['kind']), lua_str(t['needs']), lua_str(t['behind'][:120]),
            ','.join('{%d,%d}' % (x, y) for x, y in cells), ','.join('{%d,%d}' % (x, y) for x, y in pxs)))
    f.write('}\n')
with open(os.path.join(OUT, 'region_maps.txt'), 'w') as f:
    f.write('# level <4193 cells in Lazy Shell order>  #=wall .=reachable from an entrance u=enclosed but unreached v=outside void\n')
    f.write('\n'.join(region_lines) + '\n')
print('levels analysed', len(level_summary), 'targets', len(targets))
print(collections.Counter(t['kind'] for t in targets))
