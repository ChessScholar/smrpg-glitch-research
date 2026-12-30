# for every one-value fill F of the never-used slot: is there a cut where the sum fits, and are the needed story marks on?
n=open('io/fit60.bin','rb').read()[:0x7FE]
need=[(0x458,3,'stops 3,4 shown'),(0x458,5,'stop 5 shown'),(0x460,7,'road 3-4'),(0x460,5,'road 4-5')]
LO,HI=-41-0,76  # how far the jump timing alone moves the sum, from the 64 timings measured
ok=[];near={}
for F in range(256):
    for c in range(0x3D5,0x461):
        t=(sum(n[:c])+F*(0x7FC-c)+F*257-0xFFFF+32768)%65536-32768   # 0 = file loads
        if all((( n[a] if a<c else F)>>b)&1 for a,b,_ in need):
            near.setdefault(F,[]).append((abs(t),t,'%X'%c))
            if LO<=-t<=HI: ok.append(('%02X'%F,'%X'%c,t))
print('fills whose marks fit:',' '.join('%02X'%f for f in sorted(near))); print('also sum in reach by jump timing alone:',ok)
for F in sorted(near): print('%02X best miss'%F,min(near[F])[1:])
