from scan import *
S=[(ev,i) for ev,(b,cm) in E.items() for i,(o,c) in enumerate(cm) if c[:2]==b'\xfd\x4a']
print(len(S))
def nm(L):
    try: return R.level_name(L)[:22]
    except Exception: return ''
for ev,i in S:
    b,cm=E[ev]; h=sorted(H[ev]); print('\nEV',ev,'n',len(cm),'homes',len(h),[(t,L,nm(L)) for t,L in h[:40]],'<-',callers(ev)[:12])
    print('  before',' '.join(c.hex()[:20] for o,c in cm[max(0,i-9):i]),'| after',' '.join(c.hex()[:14] for o,c in cm[i+1:i+5]))
