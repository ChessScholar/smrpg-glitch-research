"""floor2.py : like floor.py but Mario is put in mid jump first, so he really falls (TEST ONLY, position poked). Shows what he can stand on around each box, objects too"""
from floor import *
def f2(room):
    try:
        e=new(); d,src=base_save(room); o=BX[room]
        if not enter(e,d,room): return room,src,'noenter',None
        for i in range(80):
            e.step('',1)
            if raw(e)[2]%16==0 and i>40: break
        z0=raw(e)[2]; e.step('B',3); e.step('',7); S=e.save(); R={}
        for dy in range(-20,45,4):
            for dx in range(-40,41,8):
                e.load(S); w16(e,0x2000,(o['x']+dx)*16); w16(e,0x2002,(o['y']+dy)*16); w16(e,0x2004,z0+60*16); 
                for i in range(50):
                    e.step('',1)
                    if mode(e)!=0xC0 or raw(e)[2]>z0+70*16: R[dx,dy]='BOX'; break
                else:
                    r=raw(e); R[dx,dy]=round((r[2]-z0)/16,1) if okay(e,room) and abs(r[0]/16-o['x']-dx)<4 and abs(r[1]/16-o['y']-dy)<4 else None
        return room,src,z0/16,R
    except Exception as x: return room,'','ERR %r'%x,None
if __name__=='__main__':
    from multiprocessing import Pool
    rs=[int(a,16) for a in sys.argv[1:]] or sorted(BX)
    with Pool(15) as p:
        for room,src,z,R in p.imap_unordered(f2,rs):
            if R is None: print('%03X'%room,src,z); continue
            v=sorted({q for q in R.values() if q not in(None,'BOX')}); mid=[q for q in v if 3<=q<=40]
            print('%03X %s z0 %s floors %s %s'%(room,src,z,v,'<<<<' if mid else ''))
            if mid or len(sys.argv)>1:
                for dy in range(-20,45,4): print('    %+3d '%dy+' '.join('%5s'%('.' if R[dx,dy] is None else R[dx,dy]) for dx in range(-40,41,8)))
