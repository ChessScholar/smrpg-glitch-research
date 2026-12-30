# floor heights of the rooms on the new route -> lib/maps2.lua (static ROM data), plus a text picture
import sys; H='C:/SMRPG/smrpg-hunt-early3/scripts'; sys.dont_write_bytecode=True; sys.path.insert(0,H)
import smrpg_static as S
R=S.Rom('C:/SMRPG/SMRPG-LazyLocke/bot/rom/SMRPG_J_bot.sfc'); R.cache_dir=H; T=R.solid_tiles()
out=[]; pic=open('../out/floors.txt','w')
for r in map(int,sys.argv[1:]):
    m=R.level_solidity(r); f={i:T[v&0x3FF]['floor_px'] for i,v in enumerate(m) if v!=0 and not T[v&0x3FF]['solid']}
    out.append('FL[%d]={'%r+','.join('[%d]=%d'%z for z in f.items())+'}'); G={S.cell_xy(i):h for i,h in f.items()}
    if not G: print(r,'empty'); continue
    ys=[y for x,y in G]; print('== room',r,file=pic)
    for y in range(min(ys),max(ys)+1): print('%3d '%y+('  ' if y%2 else '')+''.join('%3d '%G[x,y] if (x,y) in G else '  . ' for x in range(0,33)).rstrip(),file=pic)
open('../lib/maps2.lua','w').write('\n'.join(out))
