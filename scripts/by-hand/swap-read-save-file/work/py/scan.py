"""scan.py REF FILE.. : read copied save files. REF = the card before the tries (slot 2 new, slot 1 old). Read only. Says for every slot what the Reset left."""
import sys
def slots(f): d=open(f,'rb').read(); return [d[i*0x800:i*0x800+0x7FE] for i in range(4)]
def look(x,N,O):
    """('early'/'late'/'HIT'/'NEAR',D,..) ; NEAR: party of the new save, Swap of the old one, total off by D"""
    chk=lambda b:(sum(b[:0x7FC])+x[0x7FC]+256*x[0x7FD])&0xFFFF; y=N[:1]+x[1:]
    if x==O: return ('early',)
    if chk(x)==0xFFFF: return ('HIT',) if x[0x3C2]==3 and x[0x452]&4 else ('late',) if not x[0x452]&4 else ('other',)
    D=(chk(y)-0xFFFF+0x8000)%0x10000-0x8000
    if x[0x3C2:0x3C8]==N[0x3C2:0x3C8] and x[0x452]&4 and x[1:0x3C0]==N[1:0x3C0]: return ('NEAR',D,x[0x3D4])
    c=next((c for c in range(0x7FD,0,-1) if x[c-1]==N[c-1]!=O[c-1]),0); return ('cut',D,'about %X'%c)
if __name__=='__main__':
    R=slots(sys.argv[1]); print('new save: %d coins, height %02X   old save: %d coins, height %02X'%(R[1][0xAF]+256*R[1][0xB0],R[1][0x3D4],R[0][0xAF]+256*R[0][0xB0],R[0][0x3D4]))
    for f in sys.argv[2:]: print(f,*['slot %d: %s'%(i+1,' '.join(map(str,look(x,R[1],R[0])))) for i,x in enumerate(slots(f)) if i!=1],sep=' | ')
