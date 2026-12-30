from fm import *
V={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0),'UL':(-1,-.5),'UR':(1,-.5),'DL':(-1,.5),'DR':(1,.5)}
def goto(e,x,y,tol=6,lim=400,log=None):
    """greedy walk, buttons only; sidesteps when stuck. stops on room change or fight"""
    r0=e.room(); n=0; stuck=0; side=0
    while n<lim and e.room()==r0 and e.wram[0xB]==0xC0:
        px,py,_=e.pos(); dx,dy=x-px,y-py
        if abs(dx)<=tol and abs(dy)<=tol: return True
        d=max(V,key=lambda k:(V[k][0]*dx+V[k][1]*dy)/(V[k][0]**2+V[k][1]**2)**.5)
        if stuck: d=['UL','DR','UR','DL','L','R','U','D'][(side)%8]; side+=1
        k=16 if stuck else 6; e.step(d,k); n+=k
        if log is not None: log.append((d,k))
        q=e.pos(); stuck=(abs(q[0]-px)+abs(q[1]-py)<2) and not stuck
    return e.room()!=r0
