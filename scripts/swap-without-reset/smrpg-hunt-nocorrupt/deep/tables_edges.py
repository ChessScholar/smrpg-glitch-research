# do any tile or solidity mods write outside their map?  layer maps 7F:0000 / 2000 (2 bytes a cell) / 4000 (1 byte), solidity 7F:B000-D0C1
from tables_rooms import *
from tables_tilemods import tmods
from tables_flags import smods
def widths(n):
    p,q=room(n); c=r[q+13]>>6; return {0:(32,128),1:(64,64)}.get(c,(128,32))    # C0:1B7C
if __name__=='__main__':
    from collections import Counter
    print('map sizes',Counter(widths(n) for n in range(511)))
    bad=[]; mx=[0,0,0]
    for n in range(511):
        for i,(x,y,w,h,lay,b,s) in enumerate(tmods(n)[0]):
            top=(y+h-1)*widths(n)[0]+x+w-1
            for k,sz in ((0,4096),(1,4096),(2,4096)):
                if lay>>k&1:
                    mx[k]=max(mx[k],top)
                    if top>=sz: bad.append((n,i,x,y,w,h,lay,top))
    print('tile mod last cell per layer (64 wide)',mx,'outside:',bad[:20],len(bad))
    sb=[];m=0
    for n in range(511):
        for i,(x,y,w,h,f,s) in enumerate(smods(n)[0]):
            W=widths(n)[0]; c=(W+1)*(y//2)+(W//2+1 if y&1 else 0)+x      # C0:F75A, word cells
            last=c+(w-1)*(W//2+1)+(h-1)*(W//2)                         # C9:5204, +88 per step, +8A per row (bytes)
            m=max(m,last)
            if last>=4193: sb.append((n,i,x,y,w,h,last))
    print('solidity mod last cell',m,'of 4193; outside:',sb[:10],len(sb))
