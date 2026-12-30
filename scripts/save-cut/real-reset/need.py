# need.py resaved.bin image : for each value of byte 3D4, which cuts in 3C8-452 pass (checksum = 16-bit sum)
import sys
a=open('io/'+sys.argv[1],'rb').read()[:0x7FE]; o=open('img/'+sys.argv[2],'rb').read()[:0x7FE]
diff=sum(a[:0x3C8])-sum(o[:0x3C8]); d={}
for k in range(0x3C8,0x453):
    v=a[0x3D4]-diff if k>0x3D4 else None
    if v is None:
        if diff==0: d.setdefault(-1,[]).append(k)
    elif 0<=v<=255: d.setdefault(v,[]).append(k)
    diff+=a[k]-o[k]
print('now %02X'%a[0x3D4], {'%02X'%v:'%X-%X(%d)'%(k[0],k[-1],len(k)) for v,k in sorted(d.items())})
