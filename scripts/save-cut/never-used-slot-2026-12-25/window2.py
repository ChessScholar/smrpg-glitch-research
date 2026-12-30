"""two-reset idea: first reset leaves a slot = new bytes up to B, FF after (sum may fail; the game only writes FF to byte 0). A second, wide reset then
replaces bytes 0..3D3 with a later save. For each boundary B: how much must the front part (bytes 0-3D3) change so the sum passes?"""
import sys
b=open(sys.argv[1],'rb').read(); n=0x7FF; y=b[1:n]
t=sum(y[:0x3D5]); need={}
for c in range(0x3D5,0x453): need[c]=(-(t+0xFF*(0x7FC-c))+32768)%65536-32768; t+=y[c]
front=y; items=y[0x64:0xAF]; free=sum(x==0xFF for x in items)
print('empty item, gear and key spots now',free,'-> filling all of them lowers the sum by about',sum(255-0x70 for x in items if x==0xFF)); print('spots in use',75-free,'-> selling all raises it by about',sum(255-x for x in items if x!=0xFF))
print('needed change per boundary:',{'%X'%c:need[c] for c in range(0x452,0x3D4,-6)})
