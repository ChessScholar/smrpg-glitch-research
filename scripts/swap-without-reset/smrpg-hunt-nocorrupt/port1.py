# FORCED start: save 019 party (before the portrait room?) warped to room 195, HP set to 1, wrong portrait, then lose the fight with buttons (defend only)
from bean1 import warp,e,b,R
from lab import *
import pickle,time,random
T=time.time(); ob=lambda k:tuple((b[0x2000+96*k+i]|b[0x2001+96*k+i]<<8)>>4 for i in (0,2,4))
import smrpg_static as S
from paths import ROMS
r=S.Rom(ROMS['JP']); print('npcs 195',[(n['idx'],n['base'],n['trigger'],n['instances'][0] if n['instances'] else None) for n in r.npcs(195)][:10]); print('exits',[(x.get('dest'),x.get('x'),x.get('y')) for x in r.exits(195)])
warp(195,16,30,0x40); print(e.room(),e.pos(),'free %02X'%e.iram[0x113],'7043 %02X 7024 %02X'%(e.ev(0x7043),e.ev(0x7024)),[(k,ob(k),'%02X'%b[0x2007+96*k]) for k in range(7,16)]); shot(e,'../out/port0.png'); pickle.dump(e.save(),open('../out/port0.st','wb')); print('%d s'%(time.time()-T))
