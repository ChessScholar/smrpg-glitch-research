# offline, read-only: key item list and the 15 bytes after it in every preset save (slot 1)
import os, glob
from paths import SAVES
n=0
for f in sorted(glob.glob(os.path.join(SAVES,'**','*.srm'),recursive=True)):
    b=open(f,'rb').read()[:0x800]; k=b[0xA0:0xAF]; full=sum(x!=0xFF for x in k); a=b[0xAF:0xBE]
    ff=[ '%02X'%(0xAF+i) for i,x in enumerate(a) if x==0xFF]
    n+=1
    if n<=8 or full>=11 or ff: print(os.path.basename(f)[:26].ljust(26),'room',b[0x3C0]|(b[0x3C1]&1)<<8,'keys',full,k.hex(),'after',a.hex(),'FF at',ff)
print(n,'saves')
