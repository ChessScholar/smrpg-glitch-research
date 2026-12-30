"""replays INPUTS.md text itself, not the json"""
from lab import *
import re
for tag,h in (('JP','JP 1.0: '),('US','US: ')):
    t=[l for l in open('../INPUTS.md') if l.startswith(h)][0][len(h):].strip()
    if t=='identical to JP': t=[l for l in open('../INPUTS.md') if l.startswith('JP 1.0: ')][0][8:].strip()
    e=emu(tag); e.load(state(tag,29)); g=lambda:list(e.wram[S+20:S+30]); b=g()
    for x in t.split():
        k,n=x.split(':'); e.step('' if k=='-' else k,int(n))
    while e.flag(0x7076,0): e.step('',20)
    for i in range(75): press(e,'A',2,28)
    a=g(); print(tag,'Peach lv',b[0],a[0],'growth',[a[i]-b[i] for i in range(3,10)]); e.lib.retro_unload_game()
