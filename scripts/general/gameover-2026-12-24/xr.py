# find references: long/abs operands to addresses
from paths import ROMS; import sys,re
rom=open(ROMS[sys.argv[1]],'rb').read()
for s in sys.argv[2:]:
    b=bytes.fromhex(s)
    print(s,['%02X:%04X'%(0xC0+(m.start()>>16),m.start()&0xffff) for m in re.finditer(re.escape(b),rom)][:40])
