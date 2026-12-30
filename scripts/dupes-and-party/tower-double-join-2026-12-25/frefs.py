# every script command that reads or writes a flag:  frefs.py 7063.5 7067.2
import sys
import wm, ctx
from wm import D,homes
sys.stdout.reconfigure(encoding='utf8')
for a in sys.argv[1:]:
    ad,b=a.split('.'); ad=int(ad,16); b=int(b); print('##',a)
    for i,ops in D.items():
        for k,o in enumerate(ops):
            h=[w for w in o['w'] if w[0]==ad and (w[1]==b or w[1] is None)]
            c=[x for x in (o['cond'] or []) if x[1][0]=='bit' and x[1][1]==ad and x[1][2]==b]
            if h or c: print('  ev%d op%d/%d %06X %-10s %s %s | %s'%(i,k,len(ops),o['off'],o['raw'][:10],'W'+str(h[0][4]) if h else '', 'if=%s->%06X'%(c[0][1][3],c[0][0]) if c else '',' '.join(sorted(homes(i))[:5])))
