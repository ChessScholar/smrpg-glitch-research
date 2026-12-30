# FORCED knockouts: edit HP of the two Marios at fight start, enemy party weak; then win with A mashing. arg = case
import time
from fightlib import *
case=sys.argv[1]
r=Legs(open('../out/5_end.bin','rb').read(),5); e=r.e; e.load(pickle.load(open('../out/w3.st','rb')))
def hp(a,v): e.wram[a+0x11]=v&255; e.wram[a+0x12]=v>>8
SP=(0xFB80,0xFB00,0xFA80)
if 'a' in case: hp(SP[0],1)
if 'b' in case: hp(SP[1],1)
if 'c' in case: hp(SP[2],1)
if 'x' in case: hp(SP[0],7); hp(SP[1],30)       # survive with different HP: which one is kept
for k in range(3):
    if 'x' in case or 'w' in case: e.wram[0xFC11+0x80*k]=1; e.wram[0xFC12+0x80*k]=0
def st(): return ' | '.join('f%02X hp%d'%(e.wram[a],e.u16(e.wram,a+0x11)) for a in SP)
def en(): return ' '.join('%02X:%d'%(e.wram[0xFC00+0x80*k],e.u16(e.wram,0xFC11+0x80*k)) for k in range(3))
print(case,'start',st(),en()); T=time.time(); last=None; k=0; pic=0; btn='B' if 'd' in case else 'A'
while time.time()-T<40 and k<14000:
    allko=all(e.wram[a]&0x40 for a in SP[:2])
    any_ko=any(e.wram[a]&0x40 for a in SP)
    e.step((btn if not any_ko else 'A') if k%24<3 else ''); k+=1
    s=st()+' || '+en()
    if s!=last:
        print(case,k,s,flush=True); last=s
    if any_ko and pic==0: pic=k
    if pic and k==pic+200: shot(e,'../out/ko_%s.png'%case)
    if e.wram[0xB]==0xC0: break
print(case,'end',k,'0B',hex(e.wram[0xB]),'room',e.room(),'party',r.party(),'Mario block hp',e.u16(e.wram,0x1F801),'exp',e.u16(e.wram,0x1F80A),'coins',r.coins()); shot(e,'../out/ko_%s_end.png'%case)
