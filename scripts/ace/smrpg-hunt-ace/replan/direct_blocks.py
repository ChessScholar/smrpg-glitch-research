# is there a block the cursor can reach that already has party id 66h and a jump at +20h? (swap it straight onto member 2)
import pickle,glob,collections
B={}
for f in glob.glob('../../out/rooms_JP_*.pkl'):
    for r,x in pickle.load(open(f,'rb')).items(): B[x[0]]=x[1]
hit=collections.defaultdict(list); ids=0
for r,w in B.items():
    for s in range(3,256):
        b=w[0x80*s:0x80*s+0x80]
        if len(b)==0x80 and b[1]==0x66:
            ids+=1
            if b[0x20] in (0x20,0x4C,0x5C,0x22,0x6C,0xDC,0x80,0x82): hit[(s,b[0x20:0x24].hex())].append(r)
print('rooms',len(B),'blocks with id 66h',ids,'with a jump-like first byte',len(hit))
for (s,j),rs in sorted(hit.items(),key=lambda kv:-len(kv[1]))[:14]: print(' spot',s,'bytes',j,'rooms',len(rs),['%03X'%r for r in rs[:5]])
