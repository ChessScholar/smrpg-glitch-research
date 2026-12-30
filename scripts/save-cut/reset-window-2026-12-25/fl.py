# who sets flags in $7052-$7062 : event -> list, to see what sits between 'before' and 'after Bowser'
import ctx, smrpg_events as E, collections
W=collections.defaultdict(set)
for i in range(4096):
    try: ops=E.decode_event(ctx.rom,i)[2]
    except Exception: continue
    for o in ops:
        for w in o['w']:
            if isinstance(w[0],int) and 0x7052<=w[0]<=0x7062 and w[1] is not None: W[(w[0],w[1])].add((i,w[3]))
import json
json.dump({'%04X.%d'%k:sorted(map(str,v)) for k,v in W.items()},open('flags.json','w'))
print(len(W)); 
for k in sorted(W): 
    if k[0]>=0x7053 : print('%04X.%d'%k,sorted(W[k])[:6],end=' | ')
