"""all bank C3 code that can touch bank 40 slots by any route: long loads/stores, block moves, indirect-long with bank byte 40, PHA/PLB with 40"""
from paths import *
for t in('JP','US'):
    r=open(ROMS[t],'rb').read(); r=r[len(r)%1024:]; o=[]
    for i in range(0x30000,0x3FFFF-4):
        op=r[i]
        if op in(0xAF,0xBF,0xCF,0xDF,0x8F,0x9F,0x2F,0x6F,0x7F) and r[i+3]==0x40 and r[i+2]<0x20: o.append('%04X:%02X 40:%02X%02X'%(i&0xFFFF,op,r[i+2],r[i+1]))
        if op in(0x44,0x54) and r[i+1]<=0x7F and r[i+2]<=0x7F and (r[i+1]==0x40 or r[i+2]==0x40): o.append('%04X:MV %02X>%02X'%(i&0xFFFF,r[i+2],r[i+1]))
        if r[i:i+3]==b'\xa9\x40\x48' and r[i+3]==0xAB: o.append('%04X:PLB40'%(i&0xFFFF))
        if op==0xA9 and r[i+1]==0x40 and r[i+2]==0x85: o.append('%04X:LDA#40 STA $%02X'%(i&0xFFFF,r[i+3]))
    print(t,len(o),' | '.join(o))
