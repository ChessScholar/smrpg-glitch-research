"""Semantic decoding of SMRPG event and action scripts (operand layouts from
Lazy Shell's Interpreter.cs), CFGs, path conditions and memory dataflow."""
from smrpg_static import (parse_event, parse_action, parse_action_bytes, embedded_queue, u16)

FLAGS = 0x7040


def v8(p):
    return 0x70A0 + p


def v16(p):
    return 0x7000 + 2 * p


def bit_of(op, p, base_op):
    v = (op - base_op) * 256 + p
    return FLAGS + v // 8, v & 7


def loc_name(addr, bit=None, width=1):
    if bit is not None:
        return f'${addr:04X}.{bit}'
    return f'${addr:04X}' + ('w' if width == 2 else '')


def decode(kind, off, c, bank):
    """kind 'ev' or 'act'. Returns a dict describing effects of one command."""
    acc = 0x7000 if kind == 'ev' else 0x700C
    op = c[0]
    p1 = c[1] if len(c) > 1 else 0
    p2 = c[2] if len(c) > 2 else 0
    d = dict(off=off, op=op, n=len(c), r=[], w=[], cond=[], raw=c.hex())

    def J(i):
        return bank + u16(c, i) if i + 1 < len(c) else None

    def W(addr, bit=None, width=1, how='=', value=None):
        d['w'].append((addr, bit, width, how, value))

    def R(addr, bit=None, width=1):
        d['r'].append((addr, bit, width))

    def C(target, test):
        if target is not None:
            d['cond'].append((target, test))

    if kind == 'ev' and op <= 0x2F:
        d['obj'] = op
        q = embedded_queue(c)
        if q is not None:
            qb, qi = q
            try:
                sub, _ = parse_action_bytes(qb, off + qi)
            except Exception:
                sub = []
            d['queue'] = [decode('act', o, cc, bank) for o, cc in sub]
            for s in d['queue']:
                d['r'] += s['r']
                d['w'] += s['w']
                for k in ('warp', 'objlvl', 'mod'):
                    if k in s:
                        d.setdefault('queue_' + k, []).append(s[k])
        return d

    if kind == 'ev' and op == 0xFD:
        s = p1
        d['fd'] = s
        if s in (0x33, 0x34, 0x3D):
            C(J(3), ('obj', s, p2))
        elif s == 0x3E:
            d['npc_event'] = u16(c, 3) & 0xFFF
            R(0x7010, None, 6)
            C(J(5), ('npc_null',))
        elif s == 0x46:
            d['at_return_event'] = u16(c, 2) & 0xFFF
        elif s in (0x50, 0x51):
            R(0x70A7)
            d['item_dyn'] = True
        elif s in (0x52, 0x53, 0x54, 0x55, 0x56, 0x57, 0x64):
            R(acc, None, 2)
        elif s in (0x58, 0x59, 0x5A, 0x5D, 0xB8):
            W(acc, None, 2, '=', None)
        elif s == 0x5E:
            R(acc, None, 2)
            W(0x70A7, None, 1, '=', None)
        elif s in (0x96, 0x97):
            C(J(3), ('audio', s, p2))
        elif s in (0xA8, 0xA9, 0xAA):
            a, b = bit_of(s, p2, 0xA8)
            W(a, b, 1, 'set', 1)
        elif s == 0xAC:
            W(acc, None, 2, '=', None)
            d['reads_7f'] = 0xF800 + u16(c, 2)
        elif s in (0xB0, 0xB1, 0xB2):
            R(acc, None, 2)
            W(acc, None, 2, {0xB0: '&=', 0xB1: '|=', 0xB2: '^='}[s], u16(c, 2))
        elif s in (0xB3, 0xB4, 0xB5):
            R(acc, None, 2)
            R(v16(p2), None, 2)
            W(acc, None, 2, 'op', None)
        elif s == 0xB6:
            R(v16(p2), None, 2)
            W(v16(p2), None, 2, 'shl', None)
        elif s == 0xB7:
            R(v16(p2), None, 2)
            W(acc, None, 2, 'rand', None)
        elif s == 0xF0:
            C(J(4), ('trigger_in_level', (c[3] >> 1) & 0x3F, bool(c[3] & 0x80), u16(c, 2) & 0x1FF))
        elif s in (0xFE, 0xFF):
            d['ret'] = True
        return d

    if kind == 'act' and op == 0xFD:
        d['fd'] = p1
        if p1 == 0x3D:
            C(J(3), ('obj_air',))
        elif p1 == 0x3E:
            d['npc_event'] = u16(c, 3) & 0xFFF
            C(J(5), ('npc_null',))
        elif p1 in (0xB0, 0xB1, 0xB2):
            R(acc, None, 2)
            W(acc, None, 2, 'op', u16(c, 2))
        elif p1 in (0xB3, 0xB4, 0xB5):
            R(acc, None, 2)
            R(v16(p2), None, 2)
            W(acc, None, 2, 'op', None)
        elif p1 == 0xB6:
            R(v16(p2), None, 2)
            W(v16(p2), None, 2, 'shl', None)
        return d

    # ---------------- shared numbered opcodes (event numbering; action differs where noted)
    if kind == 'ev':
        if op == 0x32:
            C(J(2), ('obj_present', p1))
        elif op == 0x36:
            d['party'] = ('add' if p1 & 0x80 else 'remove', p1 & 0x1F)
        elif op in (0x37, 0x38, 0x55, 0x58):
            W(acc, None, 2, '=', None)
        elif op == 0x39:
            C(J(2), ('on_top', p1))
        elif op in (0x3A, 0x3B):
            C(J(5), ('distance', p1, p2))
        elif op == 0x3D:
            C(J(1), ('mario_air',))
        elif op == 0x3E:
            C(J(3), ('npc_null',))
        elif op == 0x3F:
            R(0x7010, None, 6)
            C(J(2), ('npc_null',))
        elif op in (0x40, 0x44, 0x45):
            d['bg_event'] = u16(c, 1) & 0xFFF
            if op != 0x40:
                W(0x701C + 2 * (p2 >> 6), None, 2, 'timer', None)
        elif op == 0x42:
            C(J(1), ('on_top_any',))
        elif op == 0x49:
            R(0x700E, None, 2)
            d['battle'] = 'dyn'
        elif op == 0x4A:
            d['battle'] = p1
        elif op == 0x4B:
            d['location'] = p1
        elif op == 0x4C:
            d['shop'] = p1
        elif op in (0x4E, 0x4F):
            d['menu'] = (p1, p2)
        elif op in (0x50, 0x51):
            d['item'] = ('add' if op == 0x50 else 'remove', p1)
        elif op in (0x52, 0x53):
            d['coins'] = ('coins' if op == 0x52 else 'frog', p1)
        elif op in (0x56, 0x57):
            R(acc, None, 2)
        elif op == 0x60 or op == 0x62:
            d['dialog'] = u16(c, 1) & 0xFFF
        elif op == 0x61:
            R(acc, None, 2)
            d['dialog'] = 'dyn'
        elif op == 0x66:
            C(J(1), ('dialog_B',))
        elif op == 0x67:
            C(J(1), ('dialog_B',))
            C(J(3), ('dialog_C',))
        elif op == 0x68:
            d['warp'] = dict(level=u16(c, 1) & 0x1FF, x=c[3], y=c[4], z=c[5] & 0x1F,
                             face=(c[5] & 0xE0) >> 5, entrance=bool(c[2] & 0x80), msg=bool(c[2] & 0x08),
                             p2=c[2])
        elif op in (0x6A, 0x6B):
            d['mod'] = dict(kind='tile' if op == 0x6A else 'solid', level=u16(c, 1) & 0x1FF,
                            idx=(c[2] & 0x3F) >> 1, flag=bool(c[2] & 0x80))
        elif op in (0xD0, 0xD1):
            d['jump_event' if op == 0xD0 else 'call_event'] = u16(c, 1) & 0xFFF
            if op == 0xD0:
                d['end'] = True
        elif op in (0xF2, 0xF3):
            d['objlvl'] = dict(op='presence' if op == 0xF2 else 'trigger', obj=(c[2] >> 1) & 0x3F,
                               on=bool(c[2] & 0x80), level=u16(c, 1) & 0x1FF)
        elif op in (0xF4, 0xF5, 0xF6, 0xF7):
            R(0x70A8)
            d['objlvl'] = dict(op={0xF4: 'presence', 0xF5: 'presence', 0xF6: 'trigger', 0xF7: 'trigger'}[op],
                               obj='$70A8', on=op in (0xF4, 0xF6), level='current')
        elif op == 0xF8:
            C(J(3), ('obj_in_level', (c[2] >> 1) & 0x3F, bool(c[2] & 0x80), u16(c, 1) & 0x1FF))
        elif op in (0xFB, 0xFC):
            d['end'] = True
    else:  # action-only numbering
        if op in (0x3A, 0x3B):
            C(J(4), ('distance', p1, p2))
        elif op == 0x3C:
            C(J(3), ('unknown',))
        elif op == 0x3D:
            C(J(1), ('self_air',))
        elif op == 0x3E:
            C(J(3), ('npc_null',))
        elif op == 0x3F:
            R(0x7010, None, 6)
            C(J(2), ('npc_null',))
        elif op == 0xD0:
            d['action_script'] = u16(c, 1)
        elif op in (0xF2, 0xF3):
            d['objlvl'] = dict(op='presence' if op == 0xF2 else 'trigger', obj=(c[2] >> 1) & 0x3F,
                               on=bool(c[2] & 0x80), level=u16(c, 1) & 0x1FF)
        elif op in (0xF4, 0xF5, 0xF6, 0xF7):
            R(0x70A8)
        elif op == 0xF8:
            C(J(3), ('obj_in_level', (c[2] >> 1) & 0x3F, bool(c[2] & 0x80), u16(c, 1) & 0x1FF))

    # memory ops (same numbering in both script kinds)
    if op in (0xA0, 0xA1, 0xA2):
        a, b = bit_of(op, p1, 0xA0)
        W(a, b, 1, 'set', 1)
    elif op in (0xA4, 0xA5, 0xA6):
        a, b = bit_of(op, p1, 0xA4)
        W(a, b, 1, 'clr', 0)
    elif op in (0xA3, 0xA7):
        R(acc, None, 2)
        d['dyn_flag'] = 'set' if op == 0xA3 else 'clr'
    elif op in (0xA8, 0xA9):
        W(v8(p1), None, 1, '=' if op == 0xA8 else '+=', p2)
        if op == 0xA9:
            R(v8(p1))
    elif op in (0xAA, 0xAB):
        R(v8(p1))
        W(v8(p1), None, 1, 'inc' if op == 0xAA else 'dec', None)
    elif op in (0xAC, 0xAD):
        if op == 0xAD:
            R(acc, None, 2)
        W(acc, None, 2, '=' if op == 0xAC else '+=', u16(c, 1))
    elif op in (0xAE, 0xAF):
        R(acc, None, 2)
        W(acc, None, 2, 'inc' if op == 0xAE else 'dec', None)
    elif op in (0xB0, 0xB1):
        if op == 0xB1:
            R(v16(p1), None, 2)
        W(v16(p1), None, 2, '=' if op == 0xB0 else '+=', u16(c, 2))
    elif op in (0xB2, 0xB3):
        R(v16(p1), None, 2)
        W(v16(p1), None, 2, 'inc' if op == 0xB2 else 'dec', None)
    elif op == 0xB4:
        R(v8(p1))
        W(acc, None, 2, 'copy', ('from', v8(p1)))
    elif op == 0xB5:
        R(acc, None, 2)
        W(v8(p1), None, 1, 'copy', ('from', acc))
    elif op == 0xB6:
        W(acc, None, 2, 'rand', u16(c, 1))
    elif op == 0xB7:
        W(v16(p1), None, 2, 'rand', u16(c, 2))
    elif op in (0xB8, 0xB9):
        R(acc, None, 2)
        R(v16(p1), None, 2)
        W(acc, None, 2, '+=' if op == 0xB8 else '-=', None)
    elif op == 0xBA:
        R(v16(p1), None, 2)
        W(acc, None, 2, 'copy', ('from', v16(p1)))
    elif op == 0xBB:
        R(acc, None, 2)
        W(v16(p1), None, 2, 'copy', ('from', acc))
    elif op in (0xBC, 0xBD):
        dst, src = (v16(p2), v16(p1)) if kind == 'ev' else (v16(p1), v16(p2))
        R(src, None, 2)
        W(dst, None, 2, 'copy' if op == 0xBC else 'swap', ('from', src))
        if op == 0xBD:
            R(dst, None, 2)
            W(src, None, 2, 'swap', ('from', dst))
    elif op in (0xBE, 0xBF):
        R(0x7010 if op == 0xBE else 0x7016, None, 6)
        W(0x7016 if op == 0xBE else 0x7010, None, 6, 'copy', None)
    elif op == 0xC0:
        R(acc, None, 2)
        d['cmp'] = (acc, 2, u16(c, 1))
    elif op == 0xC1:
        R(acc, None, 2)
        R(v16(p1), None, 2)
        d['cmp'] = (acc, 2, ('mem', v16(p1)))
    elif op == 0xC2:
        R(v16(p1), None, 2)
        d['cmp'] = (v16(p1), 2, u16(c, 2))
    elif op in (0xC3, 0xC4, 0xC5, 0xC6, 0xC9, 0xCA, 0xCB):
        W(acc, None, 2, {0xC3: 'level'}.get(op, 'coord'), None)
    elif op in (0xC7, 0xC8):
        W(0x7010 if op == 0xC7 else 0x7016, None, 6, 'coords', None)
    elif op == 0xD2:
        d['goto'] = J(1)
    elif op == 0xD3:
        d['gosub'] = J(1)
    elif op == 0xD6:
        R(v16(p1), None, 2)
        d['loaded'] = (v16(p1), 2)
    elif op in (0xD8, 0xD9, 0xDA):
        a, b = bit_of(op, p1, 0xD8)
        R(a, b)
        C(J(2), ('bit', a, b, 1))
    elif op in (0xDC, 0xDD, 0xDE):
        a, b = bit_of(op, p1, 0xDC)
        R(a, b)
        C(J(2), ('bit', a, b, 0))
    elif op in (0xDB, 0xDF):
        R(acc, None, 2)
        C(J(1), ('dyn_bit', 1 if op == 0xDB else 0))
    elif op in (0xE0, 0xE1):
        R(v8(p1))
        C(J(3), ('var', v8(p1), 1, '==' if op == 0xE0 else '!=', p2))
    elif op in (0xE2, 0xE3):
        R(acc, None, 2)
        C(J(3), ('var', acc, 2, '==' if op == 0xE2 else '!=', u16(c, 1)))
    elif op in (0xE4, 0xE5):
        R(v16(p1), None, 2)
        C(J(4), ('var', v16(p1), 2, '==' if op == 0xE4 else '!=', u16(c, 2)))
    elif op in (0xE6, 0xE7):
        R(acc, None, 2)
        C(J(3), ('mask', acc, 'all_clear' if op == 0xE6 else 'any_set', u16(c, 1)))
    elif op == 0xE8:
        C(J(1), ('rand',))
    elif op == 0xE9:
        C(J(1), ('rand',))
        if len(c) >= 5:
            C(J(3), ('rand',))
    elif 0xEA <= op <= 0xEF:
        C(J(1), ('flags', op))
    elif op in (0xF9, 0xFA):
        d['restart'] = True
    elif op in (0xFE, 0xFF):
        d['ret'] = True
    return d


def decode_event(rom, ev):
    bank, start, cmds, _ = parse_event(rom, ev)
    return bank, start, [decode('ev', o, c, bank) for o, c in cmds]


def decode_action(rom, a):
    bank, start, cmds, _ = parse_action(rom, a)
    return bank, start, [decode('act', o, c, bank) for o, c in cmds]


# ---------------------------------------------------------------- CFG / paths
def successors(ops, i, start_off):
    d = ops[i]
    nxt = i + 1 if i + 1 < len(ops) else None
    idx = {o['off']: k for k, o in enumerate(ops)}
    out = []
    if d.get('ret') or d.get('end'):
        return out
    if d.get('restart'):
        return [(0, None)]
    if 'goto' in d:
        k = idx.get(d['goto'])
        return [(k, None)] if k is not None else [('ext', d['goto'])]
    for tgt, test in d['cond']:
        k = idx.get(tgt)
        out.append((k if k is not None else ('ext', tgt), (test, True)))
    if nxt is not None:
        out.append((nxt, (d['cond'][0][1], False) if len(d['cond']) == 1 else None))
    return out


def enumerate_paths(ops, start_off, goal, max_paths=200, max_len=400):
    """Yield (index_of_goal_op, [conditions]) for every path from entry to an op satisfying goal(op)."""
    idx = {o['off']: k for k, o in enumerate(ops)}
    results = []
    stack = [(0, [], frozenset())]
    while stack and len(results) < max_paths:
        i, conds, seen = stack.pop()
        if i is None or not isinstance(i, int) or i >= len(ops) or i in seen or len(seen) > max_len:
            continue
        d = ops[i]
        if goal(d):
            results.append((i, conds))
        seen2 = seen | {i}
        for j, c in successors(ops, i, start_off):
            if isinstance(j, tuple):
                continue
            stack.append((j, conds + ([c] if c else []), seen2))
    return results
