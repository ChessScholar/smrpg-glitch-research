import pickle
d = pickle.load(open(r'C:\SMRPG\smrpg-hunt-ace\out\walkdumps.pkl', 'rb'))
M = {k: v[2] for k, v in d.items()}
OPS = {0x20, 0x4C, 0x22, 0x5C, 0x80, 0x82, 0x6C, 0xDC, 0x7C, 0xFC}
for ident, base in ((0x66, 0x20), (0x67, 0x10)):
    has_id, has_op, both, vary = [], [], [], []
    for S in range(256):
        o = S * 128
        ids = {m[o + 1] for m in M.values()}
        ops = {m[o + base] for m in M.values()}
        four = {bytes(m[o + base:o + base + 4]) for m in M.values()}
        if ident in ids: has_id.append(S)
        if ops & OPS: has_op.append(S)
        if any(m[o + 1] == ident and m[o + base] in OPS for m in M.values()): both.append(S)
        if len(ids) > 1 and len(four) > 1: vary.append((S, len(ids), len(four)))
    print('id %02X: blocks with that id at +1:' % ident, has_id)
    print('  blocks with a jump opcode at +%02X:' % base, len(has_op), has_op[:60])
    print('  both at once:', both)
    print('  both places vary across 13 rooms:', len(vary), [s for s, a, b in vary])
