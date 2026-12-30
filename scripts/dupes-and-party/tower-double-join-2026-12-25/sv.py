import sys,glob,os
from paths import SAVES
sys.stdout.reconfigure(encoding='utf8')
M='MPBGm'  # 0 Mario 1 Peach 2 Bowser 3 Geno 4 Mallow
def load(n):
    f=[x for x in glob.glob(SAVES+'/*.srm') if os.path.basename(x).startswith('%03d'%n)][0]
    return f,open(f,'rb').read()
def bit(s,a,b): return s[0x3F0+a-0x7000]>>b&1
if __name__=='__main__':
  for n in range(55):
    f,b=load(n)
    for k in range(4):
        s=b[0x800*k:0x800*k+0x800]
        if s[0]==0xFF or s[:16]==b'\xff'*16: continue
        if k>0 and s==b[:0x800]: print('   slot',k+1,'same'); continue
        print('%03d s%d %-30s room %02X%02X size %d list %s bits 7062.2=%d 63.5=%d 67.2=%d 5D.1=%d 5D.5=%d 81.6=%d 83.6=%d 81.3=%d 53.6=%d coins %d frog %d sum %02X%02X'%(n,k+1,os.path.basename(f)[4:-4][:30],s[0x3C1],s[0x3C0],s[0x3C2],s[0x3C3:0x3C8].hex(),bit(s,0x7062,2),bit(s,0x7063,5),bit(s,0x7067,2),bit(s,0x705D,1),bit(s,0x705D,5),bit(s,0x7081,6),bit(s,0x7083,6),bit(s,0x7081,3),bit(s,0x7053,6),s[0xAF]|s[0xB0]<<8,s[0xB3]|s[0xB4]<<8,s[0x7FF],s[0x7FE]))
