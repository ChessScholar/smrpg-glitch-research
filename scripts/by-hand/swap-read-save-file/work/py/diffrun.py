import sys
from itertools import groupby
C='../cards/'
def slot(f,i): d=open(C+f,'rb').read(); return d[i*0x800:i*0x800+0x800]
def show(t,n,o,a=0x3C7,b=0x452):
    D=[(c,sum(n[:c])-sum(o[:c])) for c in range(a,b)]
    print(t); print('  runs:',' | '.join('%X-%X:%d(%d)'%(g[0][0],g[-1][0],k,len(g)) for k,g in ((k,list(g)) for k,g in groupby(D,key=lambda x:x[1]))))
    print('  bytes that differ 3C0-452:',' '.join('%X:%02X/%02X'%(i,n[i],o[i]) for i in range(0x3C0,0x453) if n[i]!=o[i]))
if __name__=='__main__':
    p='card_plain_016_012.bin'
    show('plain preset 012 over plain preset 016',slot(p,1),slot(p,0))
    q='card_after_setup_run1.bin'
    show('after setup: 012 over 016 traded (slot 4)',slot(q,1),slot(q,3))
    show('012: before setup against after setup',slot(p,1),slot(q,1))
    show('016: before setup against after setup',slot(p,0),slot(q,3))
    show('card_ON: slot 2 over 1',slot('card_ON.bin',1),slot('card_ON.bin',0))
