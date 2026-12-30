import sys, io, contextlib
sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    import acc
for r in (0x122,0x11C):
    print('%03X'%r, [ {k:v for k,v in n.items() if k not in ('off',)} for n in acc.R.npcs(r)])
    print(' exits',[(x['x'],x['y'],x['dest']) for x in acc.R.exits(r)])
ops=acc.dec(3183); print(' | '.join('%s %s'%(r.hex(),str(o.get('name',o.get('desc','')))[:30]) for o,r in ops[:6]))
