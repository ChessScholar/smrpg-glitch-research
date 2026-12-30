"""which cuts pass for heights 49 (old) and 45 (new), same camera, at Mario's Pad"""
b=open('../out/card_pad.bin','rb').read(); O=bytearray(b[0:0x7FE]); N=bytearray(b[0x800:0xFFE])
def cs(F): s=sum(F[:0x7FC]); c=(0xFFFF-s)&0xFFFF; F[0x7FC]=c&255; F[0x7FD]=c>>8; return F
def ok(F): return (0xFFFF-sum(F[:0x7FC]))&0xFFFF==F[0x7FC]|F[0x7FD]<<8
print('card files ok',ok(O),ok(N))
for ho,hn in((0x45,0x45),(0x49,0x45),(0x45,0x46)):
    o=bytearray(O); n=bytearray(N); o[0x3D4]=ho; n[0x3D4]=hn; cs(o); cs(n)
    g=[c for c in range(1,0x7FC) if ok(n[:c]+o[c:])]; r=[]
    for c in g:
        if r and r[-1][1]==c-1: r[-1][1]=c
        else: r.append([c,c])
    print('%02X/%02X'%(ho,hn),[('%X'%x,'%X'%y,y-x+1) for x,y in r])
