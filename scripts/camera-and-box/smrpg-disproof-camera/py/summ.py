import sys,glob,json,collections,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name in sys.argv[1:]:
    R=[json.loads(l) for f in glob.glob(H+'/out/%s_[0-9]*.jsonl'%name) for l in open(f)]
    A=[r for r in R if r['ok']==1]; F=[r for r in R if r['ok']==0]; S=[r for r in R if r['ok']==-1]
    cams=collections.Counter((r['room'],r['x'],r['y'],r['cam']) for r in A)
    print('==',name,'saves',len(A),'fails',len(F),'setup-discards',len(S),'reentered',sum(1 for r in A if r['reent']),'cams',len(cams))
    for (rm,x,y,c),n in cams.most_common(5):
        g=[r for r in A if r['cam']==c]; st=collections.Counter((r['style'],'E' if r['early'] else 'B','air' if r['air'] else '') for r in g)
        print('  ',n,rm,x,y,c,'heights',dict(collections.Counter(r['h'] for r in g).most_common(20)) if n>2 else g[0]['h'],'pre',len({r['pre'] for r in g}), '' if n==cams.most_common(1)[0][1] else dict(st))
        if n!=cams.most_common(1)[0][1]: print('      ex',g[0]['seed'],g[0]['n'],g[0]['w'],g[0]['land'],g[0]['tr'],g[0]['jx'])
    print('   land',collections.Counter(tuple(r['land']) for r in R if 'land' in r).most_common(4))
    print('   why',collections.Counter((r['why'],r['style'],'air' if r['air'] else '') for r in F).most_common(8),collections.Counter(r['why'] for r in S).most_common(3))
