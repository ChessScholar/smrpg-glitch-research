import pickle,collections,sys
from modules_lib import *
seen,src,tb=pickle.load(open('modules_c3map.pk','rb'))
S={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP'}
M=Map(lambda a:True); G=collections.defaultdict(list)
for (pc,m,x) in sorted(seen):
    op,mn,mode,L,v=M.ins(pc,m,x)
    if mn not in S or mode in('acc','imp'): continue
    if mode in('dp','abs'): continue
    if mode=='long':
        bk=v>>16
        if bk in(0x7E,): continue
        if bk==0 and 0x2100<=(v&0xffff)<0x2300 or bk==0 and 0x4200<=(v&0xffff)<0x4400: continue
    G[mode].append((pc,mn,v,'m%dx%d'%(m,x)))
for k in G:
    print('##',k,len(G[k]))
    by=collections.defaultdict(list)
    for pc,mn,v,f in G[k]: by[v].append('%04X%s%s'%(pc&0xffff,{'STA':'','STZ':'z','INC':'+','DEC':'-'}.get(mn,mn),f[1]))
    for v in sorted(by): print('  %X: %s'%(v,' '.join(sorted(set(by[v])))))
