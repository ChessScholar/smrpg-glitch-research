import pickle,collections,sys
RES=pickle.load(open('iram_storesb.pk','rb'))
W=lambda mn,m,x:(1 if m else 2) if mn not in('STX','STY') else (1 if x else 2)
ok=lambda b:b==-1 or b<0x40 or 0x80<=b<0xC0
for name,(seen,stores,tabs) in RES.items():
    print('=====',name); g=collections.defaultdict(set)
    for (pc,m,x),(mn,mode,v,ds,_) in sorted(stores.items()):
        w=W(mn,m,x)
        for (D,B) in ds:
            if mode in('abs,x','abs,y') and ok(B) and (v<0x3038 or v>=0xD000): g['%s DB%s'%(mode,B)].add('%06X %s $%04X w%d'%(pc,mn,v,w))
            if mode in ('(dp),y','(dp)','(dp,x)','(sr),y') and ok(B): g[mode].add('%06X $%02X'%(pc,v))
            if mode in('[dp]','[dp],y'): g[mode].add('%06X $%02X'%(pc,v))
            if mode=='mv' and ok(v&255): g['mv'].add('%06X %04X'%(pc,v))
            if mode=='long,x' and ok(v>>16): g['long,x'].add('%06X %06X'%(pc,v))
    for k in sorted(g):
        # cluster
        print(' ',k,len(g[k])); 
        L=sorted(g[k]); print('    ',L[:int(sys.argv[1])])
