"""Event dataflow analysis: warps, wrong-warp selectors, stale scratch reads,
entrance-event skips.  Usage: python3 -I analyze_events.py ROM NAMES CACHE OUTDIR"""
import collections
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from smrpg_static import Rom, N_LEVELS, cell_index  # noqa: E402
from smrpg_events import decode_event, decode_action, loc_name  # noqa: E402

rom = Rom(sys.argv[1], sys.argv[2], sys.argv[3])
OUT = sys.argv[4]
os.makedirs(OUT, exist_ok=True)
T = rom.solid_tiles()

# ------------------------------------------------------------------ decode everything
OPS = {}          # file offset -> op dict (events)
OWNER = {}        # file offset -> event id
ORDER = []        # sorted offsets
ENTRY = {}        # event -> start offset
for ev in range(4096):
    bank, start, ops = decode_event(rom, ev)
    ENTRY[ev] = start
    for o in ops:
        OPS[o['off']] = o
        OWNER[o['off']] = ev
ORDER = sorted(OPS)
NEXT = {ORDER[i]: ORDER[i + 1] for i in range(len(ORDER) - 1)}
AOPS = {}
AOWNER = {}
for a in range(1024):
    bank, start, ops = decode_action(rom, a)
    for o in ops:
        AOPS[o['off']] = o
        AOWNER[o['off']] = a


def succ(off):
    d = OPS[off]
    if d.get('ret') or d.get('end'):
        return []
    if d.get('restart'):
        return [(ENTRY[OWNER[off]], None)]
    if 'goto' in d:
        return [(d['goto'], None)] if d['goto'] in OPS else []
    out = [(t, (test, True)) for t, test in d['cond'] if t in OPS]
    n = NEXT.get(off)
    if n is not None and (OWNER.get(n) == OWNER[off] or not d.get('ret')):
        # fall through (also into the next script when a script lacks a terminator)
        out.append((n, (d['cond'][0][1], False) if len(d['cond']) == 1 else None))
    return out


# ------------------------------------------------------------------ levels
LEVELS = {}
for L in range(N_LEVELS):
    music, entrance, fields = rom.fields(L)
    LEVELS[L] = dict(exits=rom.exits(L), fields=fields, entrance=entrance, npcs=rom.npcs(L),
                     smods=rom.solidity_mods(L))

# home levels of events
HOME = collections.defaultdict(set)
HOW = collections.defaultdict(set)
for L, lv in LEVELS.items():
    if lv['entrance'] is not None:
        HOME[lv['entrance'] & 0xFFF].add(L)
        HOW[lv['entrance'] & 0xFFF].add(f'entrance:{L}')
    for f in lv['fields']:
        HOME[f['event']].add(L)
        HOW[f['event']].add(f'field:{L}')
    for n in lv['npcs']:
        for it in n['instances']:
            if 'event' in it:
                HOME[it['event']].add(L)
                HOW[it['event']].add(f'npc:{L}')


def reach_ops(entry_off, limit=4000):
    """All op offsets reachable from entry (global CFG, calls not entered)."""
    seen = set()
    st = [entry_off]
    while st and len(seen) < limit:
        o = st.pop()
        if o in seen or o not in OPS:
            continue
        seen.add(o)
        for n, _ in succ(o):
            st.append(n)
    return seen


REACH = {ev: reach_ops(ENTRY[ev]) for ev in range(4096)}
CALLS = collections.defaultdict(set)   # ev -> events it can transfer to
for ev in range(4096):
    for o in REACH[ev]:
        d = OPS[o]
        for k in ('jump_event', 'call_event', 'bg_event', 'at_return_event', 'npc_event'):
            if k in d:
                CALLS[ev].add(d[k])
        for s in d.get('queue', []):
            if 'npc_event' in s:
                CALLS[ev].add(s['npc_event'])
        # shared code: code owned by other events reached through goto
        if OWNER[o] != ev:
            CALLS[ev].add(('code', OWNER[o]))
changed = True
while changed:
    changed = False
    for ev in range(4096):
        if not HOME[ev]:
            continue
        for c in CALLS[ev]:
            tgt = c[1] if isinstance(c, tuple) else c
            before = len(HOME[tgt])
            HOME[tgt] |= HOME[ev]
            if len(HOME[tgt]) != before:
                changed = True
                HOW[tgt].add(f'via:{ev}')

# action scripts used by NPCs (for home levels of action-script writers)
AHOME = collections.defaultdict(set)
for L, lv in LEVELS.items():
    for n in lv['npcs']:
        for it in n['instances']:
            AHOME[it['action']].add(L)


def lvl_list(s, k=6):
    s = sorted(s)
    return ' '.join(str(x) for x in s[:k]) + (f' (+{len(s) - k})' if len(s) > k else '')


def lname(L):
    return rom.level_name(L) if isinstance(L, int) and L < 510 else str(L)


# ------------------------------------------------------------------ memory index
WR = collections.defaultdict(list)   # key -> [(src, how, value)]
RD = collections.defaultdict(list)


def keys_of(addr, bit, width):
    if bit is not None:
        return [('bit', addr, bit)]
    return [('byte', addr + i) for i in range(width)]


def add_mem(store, src, entries, is_write):
    for e in entries:
        addr, bit, width = e[0], e[1], e[2]
        how = e[3] if is_write else None
        val = e[4] if is_write else None
        for k in keys_of(addr, bit, width):
            store[k].append((src, how, val, addr, width))


for off, d in OPS.items():
    src = ('ev', OWNER[off], off)
    add_mem(WR, src, d['w'], True)
    add_mem(RD, src, d['r'], False)
for off, d in AOPS.items():
    src = ('act', AOWNER[off], off)
    add_mem(WR, src, d['w'], True)
    add_mem(RD, src, d['r'], False)

# a byte-level write also overwrites every bit of that byte
BIT_WRITERS = collections.defaultdict(list)
for k, lst in WR.items():
    if k[0] == 'bit':
        BIT_WRITERS[(k[1], k[2])] += [(s, h, v, 'bit') for s, h, v, a, w in lst]
    else:
        for b in range(8):
            BIT_WRITERS[(k[1], b)] += [(s, h, v, 'byte') for s, h, v, a, w in lst]


def src_home(src):
    if src[0] == 'ev':
        return HOME[src[1]]
    return AHOME[src[1]]


def writers_of(test):
    """Writers relevant to a condition test."""
    if test[0] == 'bit':
        return BIT_WRITERS[(test[1], test[2])]
    if test[0] == 'var':
        addr, width = test[1], test[2]
        out = []
        for i in range(width):
            out += [(s, h, v, 'byte') for s, h, v, a, w in WR[('byte', addr + i)]]
        return out
    if test[0] == 'mask':
        return [(s, h, v, 'byte') for s, h, v, a, w in WR[('byte', test[1])]]
    return []


def test_str(test, taken):
    if test is None:
        return ''
    k = test[0]
    if k == 'bit':
        s = f'{loc_name(test[1], test[2])}=={test[3]}'
    elif k == 'var':
        s = f'{loc_name(test[1], None, test[2])}{test[3]}{test[4]}'
    elif k == 'mask':
        s = f'{loc_name(test[1], None, 2)} {test[2]} {test[3]:#x}'
    else:
        s = '/'.join(str(x) for x in test)
    return s if taken else f'NOT({s})'


# ------------------------------------------------------------------ entrance initialisation
def closure(ev, limit=200):
    out, st = set(), [ev]
    while st and len(out) < limit:
        e = st.pop()
        if e in out:
            continue
        out.add(e)
        for c in CALLS[e]:
            st.append(c[1] if isinstance(c, tuple) else c)
    return out


ENTR_WRITES = {}
for L in range(N_LEVELS):
    e = LEVELS[L]['entrance']
    ks = set()
    if e is not None:
        for ee in closure(e & 0xFFF):
            for o in REACH[ee]:
                for w in OPS[o]['w']:
                    for k in keys_of(w[0], w[1], w[2]):
                        ks.add(k)
                for q in OPS[o].get('queue', []):
                    for w in q['w']:
                        for k in keys_of(w[0], w[1], w[2]):
                            ks.add(k)
    ENTR_WRITES[L] = ks


def init_status(test, homes):
    if not homes:
        return 'no-home'
    if test[0] == 'bit':
        ks = [('bit', test[1], test[2]), ('byte', test[1])]
        hit = [L for L in homes if any(k in ENTR_WRITES[L] for k in ks)]
    else:
        ks = [('byte', test[1] + i) for i in range(test[2])]
        hit = [L for L in homes if any(k in ENTR_WRITES[L] for k in ks)]
    return 'all' if len(hit) == len(homes) else ('some' if hit else 'none')


# ------------------------------------------------------------------ warps
def paths_to(entry, goal_off, max_paths=64, max_steps=3000):
    """Condition lists along paths entry -> goal_off (DFS, no revisits)."""
    res = []
    st = [(entry, (), frozenset())]
    steps = 0
    while st and len(res) < max_paths and steps < max_steps * 50:
        steps += 1
        o, conds, seen = st.pop()
        if o == goal_off:
            res.append(conds)
            continue
        if o in seen or o not in OPS:
            continue
        seen2 = seen | {o}
        for n, c in succ(o):
            st.append((n, conds + (((c[0], c[1], o),) if c else ()), seen2))
    return res


warps = []
for off, d in OPS.items():
    w = d.get('warp')
    if not w:
        continue
    ev = OWNER[off]
    entries = [e for e in range(4096) if off in REACH[e] and (e == ev or HOME[e])] or [ev]
    warps.append(dict(off=off, ev=ev, entries=entries, **w))

with open(os.path.join(OUT, 'warps.csv'), 'w', newline='') as f:
    cw = csv.writer(f)
    cw.writerow(['event', 'rom_offset', 'dest_level', 'dest_name', 'x', 'y', 'z', 'face', 'runs_entrance_event',
                 'show_message', 'entry_events', 'home_levels_of_entries'])
    for w in sorted(warps, key=lambda w: (w['ev'], w['off'])):
        homes = set()
        for e in w['entries']:
            homes |= HOME[e]
        cw.writerow([w['ev'], f"{w['off']:06X}", w['level'], lname(w['level']), w['x'], w['y'], w['z'], w['face'],
                     int(w['entrance']), int(w['msg']), ' '.join(map(str, w['entries'][:8])), lvl_list(homes)])

SKIP_INTO = collections.defaultdict(set)
for w in warps:
    if not w['entrance']:
        SKIP_INTO[w['level']].add(w['ev'])

# ------------------------------------------------------------------ wrong-warp selectors
def must_write_before(entry, target_off, key):
    """True if every path entry->target writes the tested location first."""
    want = key
    seen = set()
    st = [(entry, False)]
    while st:
        o, wrote = st.pop()
        if (o, wrote) in seen or o not in OPS:
            continue
        seen.add((o, wrote))
        if o == target_off:
            if not wrote:
                return False
            continue
        d = OPS[o]
        w2 = wrote
        for e in d['w']:
            if want[0] == 'bit' and ((e[1] == want[2] and e[0] == want[1]) or (e[1] is None and e[0] <= want[1] < e[0] + e[2])):
                w2 = True
            if want[0] == 'var' and e[1] is None and e[0] <= want[1] < e[0] + e[2]:
                w2 = True
        for n, c in succ(o):
            st.append((n, w2))
    return True


SELECT_TESTS = ('var', 'bit', 'mask', 'flags', 'dyn_bit')
TEST_OFFS = collections.defaultdict(set)
selectors = []
for ev in range(4096):
    wops = [o for o in REACH[ev] if 'warp' in OPS[o]]
    if not wops:
        continue
    dests = {}
    for o in wops:
        w = OPS[o]['warp']
        key = (w['level'], w['x'], w['y'], w['z'])
        ps = paths_to(ENTRY[ev], o)
        dests.setdefault(key, []).append((o, ps))
    if len(dests) < 2:
        continue
    # variables appearing in conditions
    tested = collections.defaultdict(set)
    for key, lst in dests.items():
        for o, ps in lst:
            for p in ps:
                for test, taken, toff in p:
                    if test and test[0] in SELECT_TESTS:
                        tk = tuple(test[:3])
                        tested[tk].add((test[3] if test[0] == 'var' else None, test[4] if test[0] == 'var' else None))
                        TEST_OFFS[(ev, tk)].add(toff)
    if not tested:
        continue
    selectors.append((ev, dests, tested))

rows = []
for ev, dests, tested in selectors:
    homes = HOME[ev]
    for tkey, cmpvals in tested.items():
        if tkey[0] in ('var', 'bit'):
            wkey = ('bit', tkey[1], tkey[2]) if tkey[0] == 'bit' else ('var', tkey[1])
            if all(must_write_before(ENTRY[ev], toff, wkey) for toff in TEST_OFFS[(ev, tkey)]):
                continue
        else:
            continue
        if tkey[0] == 'var':
            test = ('var', tkey[1], tkey[2])
            wl = writers_of(test)
            vals_tested = sorted({v for op, v in cmpvals if v is not None})
            name = loc_name(tkey[1], None, tkey[2])
        elif tkey[0] == 'bit':
            test = tkey
            wl = writers_of(test)
            vals_tested = []
            name = loc_name(tkey[1], tkey[2])
        else:
            wl = []
            vals_tested = []
            name = '/'.join(map(str, tkey))
        wvals = collections.Counter()
        foreign = set()
        wsrcs = set()
        for s, how, val, gran in wl:
            wsrcs.add((s[0], s[1]))
            wvals[(how, val if not isinstance(val, tuple) else 'copy')] += 1
            sh = src_home(s)
            if sh and homes and not (sh & homes):
                foreign.add((s[0], s[1]))
        untested_vals = sorted({v for (h, v) in wvals if h == '=' and isinstance(v, int) and v not in vals_tested})
        dyn = sorted({h for (h, v) in wvals if h not in ('=', 'set', 'clr')})
        dest_desc = []
        for (lvl, x, y, z), lst in sorted(dests.items()):
            conds = set()
            for o, ps in lst:
                for p in ps[:4]:
                    conds.add(' & '.join(test_str(t, tk) for t, tk, _o in p if t and t[0] in SELECT_TESTS) or 'always')
            dest_desc.append(f'L{lvl}({x},{y},{z}) if [' + ' | '.join(sorted(conds)[:3]) + ']')
        ist = init_status(test, homes) if tkey[0] in ('var', 'bit') else 'n/a'
        skips = sorted(set().union(*[SKIP_INTO[L] for L in homes])) if homes else []
        score = (2 if untested_vals else 0) + (2 if dyn else 0) + min(len(foreign), 5) + (1 if len(dests) >= 3 else 0) + \
            {'none': 2, 'some': 1, 'all': -3, 'no-home': 0, 'n/a': 0}[ist] + (2 if ist != 'none' and skips else 0)
        rows.append(dict(score=score, event=ev, homes=lvl_list(homes), how=' '.join(sorted(HOW[ev])[:4]),
                         init_by_room_entrance=ist, entrance_skipping_warps_into_home=' '.join(map(str, skips[:8])),
                         selector=name, values_tested=' '.join(map(str, vals_tested)),
                         writer_values=' '.join(f'{h}{v}' for (h, v) in sorted(wvals, key=str)[:12]),
                         untested_assigned_values=' '.join(map(str, untested_vals)),
                         nonconst_writes=' '.join(dyn), writer_scripts=len(wsrcs),
                         foreign_writers=' '.join(f'{k}{i}' for k, i in sorted(foreign)[:10]),
                         destinations=' || '.join(dest_desc)))
rows.sort(key=lambda r: (-r['score'], r['event']))
with open(os.path.join(OUT, 'wrongwarp_candidates.csv'), 'w', newline='') as f:
    cw = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ['score'])
    cw.writeheader()
    for r in rows:
        cw.writerow(r)
print('warps', len(warps), 'warp-selector rows', len(rows))

# ------------------------------------------------------------------ stale / scratch reads
# location statistics
loc_writer_events = collections.defaultdict(set)
loc_set_clr = collections.defaultdict(set)
for (addr, b), lst in BIT_WRITERS.items():
    for s, h, v, g in lst:
        loc_writer_events[('bit', addr, b)].add((s[0], s[1]))
        loc_set_clr[('bit', addr, b)].add(h)


def effects_after(off, limit=60):
    """Consequential effects reachable from an op within `limit` steps."""
    eff = set()
    seen = set()
    st = [(off, 0)]
    while st:
        o, k = st.pop()
        if o in seen or o not in OPS or k > limit:
            continue
        seen.add(o)
        d = OPS[o]
        if 'warp' in d:
            eff.add(f"warp L{d['warp']['level']}")
        if 'mod' in d:
            eff.add(f"{d['mod']['kind']}mod L{d['mod']['level']}#{d['mod']['idx']}")
        if 'battle' in d:
            eff.add(f"battle {d['battle']}")
        if 'item' in d:
            eff.add(f"item {d['item'][0]} {d['item'][1]}")
        if 'coins' in d:
            eff.add(f"{d['coins'][0]}+{d['coins'][1]}")
        if 'objlvl' in d:
            ol = d['objlvl']
            eff.add(f"{ol['op']} obj{ol['obj']} L{ol['level']} {'on' if ol['on'] else 'off'}")
        if 'party' in d:
            eff.add(f"party {d['party'][0]} {d['party'][1]}")
        if 'location' in d:
            eff.add(f"location {d['location']}")
        for e in d['w']:
            if e[1] is not None and e[3] == 'set':
                eff.add(f'set {loc_name(e[0], e[1])}')
        for n, c in succ(o):
            st.append((n, k + 1))
    return eff


stale = []
for off, d in OPS.items():
    for tgt, test in d['cond']:
        if not test or test[0] not in ('bit', 'var'):
            continue
        ev = OWNER[off]
        if test[0] == 'bit':
            key = ('bit', test[1], test[2])
        else:
            key = ('var', test[1], test[2])
        writers = writers_of(test)
        wev = {(s[0], s[1]) for s, h, v, g in writers}
        if len(wev) < 2:
            continue
        hows = {h for s, h, v, g in writers}
        # is it read as an input (not written first in this event)?
        if must_write_before(ENTRY[ev], off, key if key[0] == 'bit' else ('var', test[1])):
            continue
        homes = HOME[ev]
        foreign = {(s[0], s[1]) for s, h, v, g in writers
                   if src_home(s) and homes and not (src_home(s) & homes)}
        eff_t = effects_after(tgt)
        nxt = NEXT.get(off)
        eff_f = effects_after(nxt) if nxt else set()
        diff = (eff_t ^ eff_f)
        conseq = sorted(x for x in diff if not x.startswith('set $70'))[:8]
        flagsets = sorted(x for x in diff if x.startswith('set $70'))[:6]
        if not conseq and not flagsets:
            continue
        both_ways = ('set' in hows and 'clr' in hows) or test[0] == 'var'
        ist = init_status(test, homes)
        skips = sorted(set().union(*[SKIP_INTO[L] for L in homes])) if homes else []
        score = min(len(foreign), 6) + (3 if any(c.startswith('warp') for c in conseq) else 0) + \
            (2 if any('mod' in c for c in conseq) else 0) + (1 if any(c.startswith(('item', 'party', 'location')) for c in conseq) else 0) + \
            (1 if both_ways else 0) + min(len(wev) // 10, 3) + \
            {'none': 3, 'some': 1, 'all': -4, 'no-home': -2}[ist] + (2 if ist != 'none' and skips else 0)
        stale.append(dict(score=score, event=ev, rom_offset=f'{off:06X}', test=test_str(test, True),
                          init_by_room_entrance=ist, entrance_skipping_warps_into_home=' '.join(map(str, skips[:8])),
                          homes=lvl_list(homes), writer_scripts=len(wev), foreign_writer_scripts=len(foreign),
                          writer_kinds=' '.join(sorted(map(str, hows))),
                          effects_differ=' ; '.join(conseq), flag_sets_differ=' ; '.join(flagsets),
                          sample_foreign=' '.join(f'{k}{i}' for k, i in sorted(foreign)[:8])))
stale.sort(key=lambda r: (-r['score'], r['event']))
with open(os.path.join(OUT, 'stale_read_candidates.csv'), 'w', newline='') as f:
    cw = csv.DictWriter(f, fieldnames=list(stale[0].keys()))
    cw.writeheader()
    for r in stale:
        cw.writerow(r)
print('stale-read rows', len(stale))

# ------------------------------------------------------------------ entrance-event skips
smap_cache = {}


def mod_effect(L, idx):
    mods = LEVELS[L]['smods']
    if idx >= len(mods):
        return 'missing'
    m = mods[idx]
    base = rom.level_solidity(L)
    opened = closed = other = 0
    for cell, t in zip(m['cells'], m['tiles']):
        b = base[cell] if cell < len(base) else 0
        bw = T[b]['solid'] and T[b]['ohz'] == 0 and T[b]['ohh'] == 0
        tw = T[t]['solid'] and T[t]['ohz'] == 0 and T[t]['ohh'] == 0
        if bw and not tw:
            opened += 1
        elif tw and not bw:
            closed += 1
        elif b != t:
            other += 1
    return f'open{opened}/close{closed}/other{other}'


def entrance_summary(L):
    e = LEVELS[L]['entrance']
    if e is None:
        return None, []
    e &= 0xFFF
    acts = set()
    for o in REACH[e]:
        d = OPS[o]
        if 'mod' in d and d['mod']['level'] == L:
            acts.add(f"{d['mod']['kind']}mod#{d['mod']['idx']}" + (f"[{mod_effect(L, d['mod']['idx'])}]" if d['mod']['kind'] == 'solid' else ''))
        if 'objlvl' in d:
            ol = d['objlvl']
            acts.add(f"{ol['op']}:obj{ol['obj']}={'on' if ol['on'] else 'off'}@L{ol['level']}")
        for q in d.get('queue', []):
            if 'objlvl' in q:
                ol = q['objlvl']
                acts.add(f"{ol['op']}:obj{ol['obj']}={'on' if ol['on'] else 'off'}@L{ol['level']}")
        if 'warp' in d:
            acts.add(f"warp:L{d['warp']['level']}")
        if 'battle' in d:
            acts.add(f"battle:{d['battle']}")
        for w in d['w']:
            if w[1] is not None:
                acts.add(f"{w[3]}:{loc_name(w[0], w[1])}")
    return e, sorted(acts)


skip_rows = []
for w in warps:
    if w['entrance']:
        continue
    L = w['level']
    if L >= N_LEVELS:
        continue
    e, acts = entrance_summary(L)
    if e is None or not acts:
        continue
    interesting = [a for a in acts if 'mod' in a or a.startswith(('presence', 'trigger', 'warp', 'battle'))]
    homes = set()
    for en in w['entries']:
        homes |= HOME[en]
    score = (3 if any('close' in a and 'close0' not in a for a in interesting) else 0) + \
        (2 if any(a.startswith('presence') and '=on' in a for a in interesting) else 0) + \
        (1 if any(a.startswith(('warp', 'battle')) for a in interesting) else 0) + (1 if interesting else 0)
    skip_rows.append(dict(score=score, warp_event=w['ev'], rom_offset=f"{w['off']:06X}", dest_level=L,
                          dest_name=lname(L), dest_xyz=f"{w['x']},{w['y']},{w['z']}", skipped_entrance_event=e,
                          entrance_does=' ; '.join(acts[:14]), warp_triggered_from=lvl_list(homes)))
skip_rows.sort(key=lambda r: (-r['score'], r['dest_level']))
with open(os.path.join(OUT, 'entrance_skip_candidates.csv'), 'w', newline='') as f:
    cw = csv.DictWriter(f, fieldnames=list(skip_rows[0].keys()))
    cw.writeheader()
    for r in skip_rows:
        cw.writerow(r)
print('entrance-skip rows', len(skip_rows))

# entrance blockers: levels whose entrance event applies solidity mods
eb = []
for L in range(N_LEVELS):
    e, acts = entrance_summary(L)
    if e is None:
        continue
    mods = [a for a in acts if a.startswith('solidmod')]
    if not mods:
        continue
    into_skip = sorted({w['ev'] for w in warps if w['level'] == L and not w['entrance']})
    into_exits = sorted({(src, ex['idx']) for src, lv in LEVELS.items() for ex in lv['exits']
                         if ex['type'] == 0 and ex['dest'] == L})
    eb.append(dict(level=L, name=lname(L), entrance_event=e, solidity_mods=' ; '.join(mods),
                   other_entrance_actions=' ; '.join(a for a in acts if not a.startswith('solidmod'))[:300],
                   entered_by_exits=' '.join(f'{s}#{i}' for s, i in into_exits[:10]),
                   entered_without_entrance_event_by=' '.join(map(str, into_skip))))
with open(os.path.join(OUT, 'entrance_mod_levels.csv'), 'w', newline='') as f:
    cw = csv.DictWriter(f, fieldnames=list(eb[0].keys()))
    cw.writeheader()
    for r in eb:
        cw.writerow(r)
print('levels whose entrance event applies solidity mods', len(eb))

# save shared structures for the region step
json.dump(dict(home={str(k): sorted(v) for k, v in HOME.items() if v},
               warps=[dict(ev=w['ev'], off=w['off'], level=w['level'], x=w['x'], y=w['y'], z=w['z'],
                           entrance=w['entrance'], entries=w['entries'][:20]) for w in warps]),
          open(os.path.join(OUT, 'event_index.json'), 'w'))
