# side check, FORCED: size 5 with an all-zero list (what one exact Reset of a 5-member save over a New Game save would leave). Does it load as five Marios? also 7 members: Peach after a load at size 6
from fightlib import *
from mk import card,fix
from sv import load
for name,nn,sz,lst in (('five',20,5,(0,0,0,0,0)),):
    s=bytearray(load(nn)[1][:0x800]); s[0x3C2]=sz; s[0x3C3:0x3C8]=bytes(lst); r=Legs(card([fix(s)]),3); e=r.e; r.load(0); print(name,r.party()); r.P('X',110,2); shot(e,'../out/%s_menu.png'%name); r.P('B',90); End(r).swapscreen(); shot(e,'../out/%s_swap.png'%name)
