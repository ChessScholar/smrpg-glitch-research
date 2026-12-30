"""floor.py : floor height around every save box (TEST ONLY, Mario's position is poked). Looks for a lower or higher floor under a box"""
from cam import *
def w16(e,a,v): e.bwram[a]=v&255; e.bwram[a+1]=v>>8&255
def f(room):
    try:
        e=new(); d,src=base_save(room); o=BX[room]
        if not enter(e,d,room): return room,src,'noenter',None
        S=e.save(); z0=raw(e)[2]; R={}
        for dy in range(-20,29,4):
            for dx in range(-32,33,8):
                e.load(S); w16(e,0x2000,(o['x']+dx)*16); w16(e,0x2002,(o['y']+13+dy)*16); w16(e,0x2004,z0+20*16); e.step('',45)
                r=raw(e); R[dx,dy]=(r[2]-z0)/16 if okay(e,room) and abs(r[0]/16-o['x']-dx)<3 and abs(r[1]/16-o['y']-13-dy)<3 else None
        return room,src,z0/16,R
    except Exception as x: return room,'','ERR %r'%x,None
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(14) as p:
        for room,src,z,R in p.imap_unordered(f,sorted(BX)):
            if R is None: print('%03X'%room,src,z); continue
            v=sorted({q for q in R.values() if q is not None}); print('%03X %s z0 %s floors %s'%(room,src,z,v))
            if len(v)>1:
                for dy in range(-20,29,4): print('    %+3d '%dy+' '.join('%5s'%('.' if R[dx,dy] is None else '%g'%R[dx,dy]) for dx in range(-32,33,8)))
