import sys
from paths import ROMS
import smrpg_events as E, smrpg_static as S
rom=S.Rom(ROMS['JP'])
desc={};k=None
for l in open('opcode_descriptions.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('###'): k=l[4:]; desc[k]={}
    elif '\t' in l: a,b=l.split('\t',1); desc[k][a]=b
def line(o,kind='ev'):
    r=o['raw']; op='%02X'%o['op']
    ks=list(desc); t=desc[ks[0] if kind=='ev' else ([x for x in ks if x.lower().startswith('action')] or ks)[0]].get(op,'')
    if op=='FD' and kind=='ev': t='FD:'+desc[ks[1]].get(r[2:4].upper(),'')
    return '%06X %-14s %s'%(o['off'],r[:14],t[:70])
def show(kind,i,lo,hi):
    b,s,ops=(E.decode_event if kind=='ev' else E.decode_action)(rom,i)
    print('--',kind,i)
    for o in ops:
        if lo<=o['off']<=hi: print('  ',line(o,kind))
if __name__=='__main__':
    print(list(desc))
    for a in sys.argv[1:]:
        kind,i,at,bef,aft=a.split(','); at=int(at,16); show(kind,int(i),at-int(bef),at+int(aft))
