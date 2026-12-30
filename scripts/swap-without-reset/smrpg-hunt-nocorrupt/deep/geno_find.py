import sys,os,re
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
from absfind import r
def f(pats,rng=((0x0,0x10000),(0x90000,0xA0000))):
    for name,p in pats:
        for a,b in rng:
            for m in re.finditer(re.escape(p),r[a:b]):
                o=a+m.start(); print('%06X %s  ctx %s | %s'%(0xC00000+o,name,r[o-8:o].hex(),r[o:o+8].hex()))
if __name__=='__main__':
    d=int(sys.argv[1],16)
    f([('STA %02X,x'%d,bytes([0x95,d])),('STZ %02X,x'%d,bytes([0x74,d])),('LDA %02X,x'%d,bytes([0xB5,d])),('STA abs60%02X'%d,bytes([0x8D,d,0x60])),('STZ abs60%02X'%d,bytes([0x9C,d,0x60])),('LDA abs60%02X'%d,bytes([0xAD,d,0x60])),('STA 60%02X,x'%d,bytes([0x9D,d,0x60])),('STA 60%02X,y'%d,bytes([0x99,d,0x60])),('STA 00%02X,x'%d,bytes([0x9D,d,0])),('STA 00%02X,y'%d,bytes([0x99,d,0]))])
