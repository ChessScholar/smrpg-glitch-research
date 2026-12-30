from scan import *
rooms=[16,33,49,62,67,74,76,95,96,227,288,301,328,337,485,7,199,201]
for L in rooms:
    n=R.npcs(L)
    def find(o,parent=None):
        if isinstance(o,dict):
            if o.get('event')==80: print(L,R.level_name(L)[:30],{k:v for k,v in o.items() if not isinstance(v,(list,tuple,dict))},'| group',{k:v for k,v in (parent or {}).items() if not isinstance(v,(list,tuple,dict))})
            for v in o.values(): find(v,o)
        elif isinstance(o,(list,tuple)):
            for x in o: find(x,parent)
    find(n)
full(2561); full(181,0,30); full(80)
# any two-byte reference to 2561 in event ops
for ev,(b,cm) in E.items():
    for o,c in cm:
        if len(c)>2 and any((c[i]|c[i+1]<<8)&0xFFF==2561 and c[0] in(0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47,0xD0,0xD1,0xFD) for i in range(1,len(c)-1)): print('ref',ev,c.hex())
