from nav import *
def settle(e,n=40):
    for _ in range(n):
        if e.wram[0xB]==0xC0 and controllable(e): return True
        e.step('',15)
    return False
def hop(e,x,y,want=None):
    """jump onto the pipe whose top is at x,y, then press Down"""
    s=e.save()
    for d,dx,dy in (('UR',-24,12),('UL',24,12),('U',0,14),('R',-32,0),('L',32,0)):
        for h in (14,20,24):
            e.load(s); goto(e,x+dx,y+dy,4,300); e.step(d+'B',h); e.step('',50); a=e.pos(); r=e.room(); e.step('D',24); e.step('',200)
            if e.room()!=r or want is not None and e.room()==want: settle(e); return d,h,a
    e.load(s); return None
