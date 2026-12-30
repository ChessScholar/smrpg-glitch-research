# Map all SA-1 programs separately and list stores able to reach I-RAM $0032-$0037
import iram_mapb as M, collections, pickle, sys, io, contextlib
P={}
C0=[(0xC08002,1,1,(0,0)),(0xC0808F,1,1,(0,0)),(0xC080AB,1,1,(0,0))]
def bk(b,l): return [(b<<16|a,0,0,(0,0)) for a in l]
P['C0 field']=C0
P['C2 battle']=bk(0xC2,[0x0556,0x08F2,0x1855,0x19C8,0x7087,0x8F4F,0x9D82,0x9DAF,0xD2C6,0xD71C,0xD237,0xD28F,0x8F68,0x906F,0x9C9D,0x9E69,0x9070,0x9DC8,0x9E7D])
P['C1 anim']=[(0xC10000|a,0,0,(0x3000,0x40)) for a in [0x0A0C,0x25D0,0x0A5C,0x3BCD,0x582B,0x57D8,0x6A3F,0x7FF2,0x8287,0x8311,0x864C,0x8BCC,0x8ECA,0x8CD0,0x8DE4,0x909F,0xAAD3,0xACD1]]
P['C3 menu']=[(0xC30000|a,1,0,(0,0)) for a in [0x0597,0x06FA,0x0DA1,0x0E78,0x10E3,0x13BF,0x143E,0x1484,0x58B1,0x5C0C,0x5D02,0x618C,0x6890,0x82DD,0x8A8A,0x8B04,0x9F7A,0xA05F,0xA04A,0xA18B,0xA7C5,0xC04B,0xCC16,0xD54A,0xD67C,0xD6AC]]
P['FF credits']=bk(0xFF,[0xA426,0xAFB5,0xB6D1,0xA899,0xA978,0xA979])
RES={}
for name,seeds in P.items():
    for q in (M.seen,M.exits,M.stores,M.ram,M.callers,M.brk): q.clear()
    M.tabs.clear()
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        for s in seeds: M.exits[s]=set(); M.push(*s,s); M.run()
    pcs={k[0] for k in M.seen}
    print('==',name,'instr',len(pcs),{hex(k):v for k,v in sorted(collections.Counter(p>>16 for p in pcs).items())},'brk',len(M.brk),['%06X'%b[0] for b in sorted(M.brk)][:8],'D',dict(collections.Counter(k[3] for k in M.seen)))
    print('   ram exits',['%s %06X>%06X'%k for k in M.ram][:12]); print('   '+buf.getvalue().replace('\n','\n   ')[:1500])
    RES[name]=(dict(M.seen),dict(M.stores),dict(M.tabs))
pickle.dump(RES,open('iram_storesb.pk','wb'))
