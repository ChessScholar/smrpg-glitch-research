# Item names, prices and shops from the calculator project, room names from Lazy Shell's list -> data/game.json
import sys,json,os
S=r'C:\SMRPG'; H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,S+r'\smrpg-calculator\py'); import build as B
nm=json.load(open(S+r'\smrpg-hunt-widewin\an\names.json',encoding='utf8'))
json.dump(dict(items={str(k):v for k,v in B.items.items()},shops={str(k):[n,s[1]] for (k,n),s in zip(B.SN.items(),B.shops)},places={str(k):v for k,v in B.places.items()},rooms=nm['LevelNames'],maps=nm['MapNames'],wmap=nm['WorldMapNames'],exp=B.exp),open(H+'/data/game.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(B.items),B.items[0x67],B.shops[0])
