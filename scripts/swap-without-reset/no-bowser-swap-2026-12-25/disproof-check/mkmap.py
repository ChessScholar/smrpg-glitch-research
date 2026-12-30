# floor map of the rooms on the route -> Lua tables (static ROM data only)
import sys; sys.path.insert(0,'../smrpg-hunt-early3/scripts'); sys.path.insert(0,'../smrpg-hunt-twice/scripts')
import smrpg_static as S, os
rom=os.path.abspath('jp.sfc'); R=S.Rom(rom); R.cache_dir=os.path.abspath('../smrpg-hunt-early3/scripts'); T=R.solid_tiles()
n=len(R.level_solidity(202)); out=['CX,CY,NB={},{},{}']
for i in range(n):
    x,y=S.cell_xy(i); out.append('CX[%d]=%d CY[%d]=%d NB[%d]={%s}'%(i,x*32+16*(y&1),i,y*8,i,','.join(str(j) for j in S.neighbours(i).values() if 0<=j<n)))
out.append('IX={}'); 
for i in range(n): x,y=S.cell_xy(i); out.append('IX[%d]=%d'%(x*1000+y,i))
out.append('FL={}')
import json; L=json.load(open('../smrpg-hunt-early3/scripts/names.json'))['LevelNames']
for r in map(int,sys.argv[1:]):
    m=R.level_solidity(r); out.append('FL[%d]={'%r+','.join('[%d]=%d'%(i,T[v&0x3FF]['floor_px']) for i,v in enumerate(m) if v!=0 and not T[v&0x3FF]['solid'])+'}'); print(r,L[r][:50],[(x['type'],x['dest'],x['x'],x['y'],x['z']) for x in R.exits(r)][:8])
open('maps.lua','w').write('\n'.join(out)); print(os.path.getsize('maps.lua'))
