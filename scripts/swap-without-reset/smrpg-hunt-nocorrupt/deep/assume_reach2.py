# assume_reach with the shared inn event 273/289 made exact (event 289 picks the town by the current room, ops 0-4), and without the never-walked debug scripts
from assume_reach import *
INN={95:85,96:86,337:337,9:7,12:12,210:209,306:305,346:343}      # bedroom -> inn hall that can send you there
def reach2(ban=(),noedge=(),extra=()):
    ne={(273,k) for k in INN}|set(noedge); start=[16]+list(extra)
    while True:
        out=reach(ban=set(ban)|{3090,1386,1390,1391},noedge=ne,rooms0=tuple(start))
        add=[k for k,h in INN.items() if h in out[0] and k not in out[0]]
        if not add: return out
        start+=add
if __name__=='__main__':
    for name,ban,ne in (('nothing banned',(),()),('no 331 (Mallow)',(331,),()),('no 2448, 2437 (Geno)',(2448,2437),()),('same, Kero pipe closed',(2448,2437),((3125,401),)),('no 1331 (Bowser)',(1331,),()),('no 668 (Peach)',(668,),())):
        ro,lo,bi,op,pe,pa=reach2(ban,ne)
        print('==',name,'rooms',len(ro),'stops',len(lo),'| 202:',202 in ro,'| 76:',76 in ro,'| Moleville:',24 in lo,'| Marrymore:',28 in lo)
        if len(ro)<60: print('   ',sorted(ro))
        if ban and 202 in ro and 331 in ban: print('   ',why(ro,lo,'L',202))
