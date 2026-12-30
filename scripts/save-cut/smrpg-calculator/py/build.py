import sys,json,struct,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dump import P; import chart
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); b=open(H+'/jp.sfc','rb').read()
nm=json.load(open(H+'/../smrpg-anycart-tas/play/items.json',encoding='utf8'))
G={k:v[0] for k,v in chart.L.items()}; G.update({0x5B:'ー',0x2A:'・',0x20:'',0x5E:'っ',0x5F:'ッ'})
for i in range(0x30,0x5B): G.setdefault(i,chr(i))
en=lambda i:re.sub(r'^[^A-Za-z]','',nm[i]).replace('~',"'").replace('}','-').replace('NauticaDress','Nautica Dress').replace('CourageShell','Courage Shell')
FIX={0xA0:'Trash can',0x73:'Flower Tab',0x7E:'Earlier Times',0x54:'Antidote Pin',0x53:"B'tub Ring",0x20:'Sonic Cymbals',0x77:'Froggie Drink',0x6C:'Kerokero Cola',0x6A:'Yoshi-Ade',0x80:'Rare Frog Coin',0x12:'Troopa Shell',0x5E:'Quartz Charm',0x06:'Froggie Stick',0xA2:'Dry Bones Flag',0xA5:'Scarecrow Bomb',0x50:'EXP Booster',0x23:'Hammer (2nd kind)',0xAF:'Mushroom (2nd kind)',0x92:'Beetle Box (1st kind)',0x93:'Beetle Box (2nd kind)'}
items={}
for i in range(5,0xB1):
    if i==95 or nm[i] in('Spare','DUMMY') or nm[i].startswith('Spare'): continue
    j=''.join(G.get(x,'') for x in b[0x3A41FC+15*i+1:0x3A41FC+15*i+11])
    items[i]=[j,FIX.get(i,en(i)),struct.unpack_from('<H',b,0x3A40F2-0x4F3+2*i)[0], 'g' if i<0x60 else 'i']
    # same test as the game (C0:C555): low two bits of the item record, and an item with price 0 is a key item
    k=b[0x3A014D+18*i]&3; items[i].append('wac'[k] if k<3 else 'i' if items[i][2] else 'k'); assert (k<3)==(i<0x60),i
SN={0:'Mushroom Kingdom',1:'Rose Town, items',2:'Rose Town, gear',4:'Moleville',5:'Marrymore (inn)',7:'Sea and Sunken Ship (Shaman)',8:'Seaside Town, before Yaridovich',13:'Seaside Town, weapons',14:'Seaside Town, armor',15:'Seaside Town, accessories',16:'Seaside Town, items',17:'Monstro Town',18:'Barrel Volcano (Hino Mart), items',19:'Barrel Volcano (Hino Mart), armor',21:'Nimbus Land',22:"Bowser's Keep, Croco's first shop",23:"Bowser's Keep, Croco's second shop"}
shops=[]
for s,n in SN.items():
    r=b[0x3A3FEC+16*s:0x3A3FEC+16*s+16]; assert r[0]==0,(s,r.hex()); shops.append([n,[x for x in r[1:] if x!=255]])
gt=b[0x3A1B39:0x3A1B39+435]; bt=b[0x3A1B39+435:0x3A1B39+870]; un=lambda t,l,c:(lambda q:[q[0],q[1]>>4,q[1]&15,q[2]>>4,q[2]&15])(t[(l*5+c)*3:(l*5+c)*3+3])
# order of characters in the tables: checked against the presets below
grow=[[un(gt,l,c) for l in range(29)] for c in range(5)]; bonus=[[un(bt,l,c) for l in range(29)] for c in range(5)]
sp=[[b[0x3A3E02+5*l+c] for l in range(29)] for c in range(5)]
exp=[struct.unpack_from('<H',b,0x3A1AFF+2*i)[0] for i in range(29)]
def enc(d,p):
    out=[];i=0
    while i<0x7FC:
        if d[i]!=p[i]:
            j=i; last=i
            while j<0x7FC and j-last<4:
                if d[j]!=p[j]: last=j
                j+=1
            out.append('%x:%s'%(i,d[i:last+1].hex())); i=last+1
        else: i+=1
    return ','.join(out)
prev=bytes(0x7FC); presets=[]
for n,d in P: presets.append([n,enc(d,prev)]); prev=d
def sl(f,i): x=open(H+'/in/'+f,'rb').read(); return x[i*0x800:i*0x800+0x7FC]
setups=[
 ["Mario's Pad and the inn (two New Games)",'pad',sl('R1.sav',0),sl('R1.sav',1)],
 ['Monstro Town, second Super Suit (preset 030)','monstro',open(H+'/in/U_O.bin','rb').read(),open(H+'/in/U_N.bin','rb').read()],
 ['Moleville, preset 015 over 012','mole',sl('MOLEVILLE_12_15_READY.srm',0),sl('MOLEVILLE_12_15_READY.srm',1)],
 ['Swap without Bowser, preset 015 alone','swap15',sl('card_pad.bin',0),sl('card_pad.bin',1)],
 ['Swap without Bowser, presets 012 and 016','swap12',sl('card_after_setup_run1.bin',3),sl('card_after_setup_run1.bin',1)],
 ['Swap line, preset 009 over 015 (tool only)','t9',sl('JP_old_015.srm',0),sl('JP_new_009.srm',0)]]
S=[]
for n,k,o,w in setups: S.append([n,k,enc(o,P[12][1]),enc(w,o)])
fresh=open(H+'/../smrpg-hunt-padhand/out/N1.bin','rb').read()
places={0x08:["マリオの家","Mario's Pad"],0x09:["マッシュロード","Mushroom Way"],0x0A:["キノコ城","Mushroom Kingdom"],0x0B:["どろぼうロード","Bandit's Way"],0x0E:["キノケロ水路","Kero Sewers"],0x0F:["ワイン川のほとり","Midas River"],0x10:["ケロケロ湖","Tadpole Pond"],0x11:["ケローズ","Rose Way"],0x12:["ローズタウン","Rose Town"],0x13:["ハナチャンの森","Forest Maze"],0x14:["パイプダンジョン","Pipe Vault"],0x18:["ドゥカティ","Moleville"],0x19:["イガ谷","Booster Pass"],0x1A:["ブッキータワー","Booster Tower"],0x1B:["ブッキー坂","Booster Hill"],0x1C:["メリー・マリー村","Marrymore"],0x1F:["星のふる丘","Star Hill"],0x20:["リップルタウン","Seaside Town"],0x21:["海","Sea"],0x22:["ちんぼつ船","Sunken Ship"],0x25:["カントリーロード","Land's End"],0x26:["モンスタウン","Monstro Town"],0x27:["ビーンズバレー","Bean Valley"],0x28:["クラウンカジノ","Grate Guy's Casino"],0x2B:["カントリーロード","Land's End"],0x2C:["モンスタウン","Monstro Town"],0x2D:["ビーンズバレー","Bean Valley"],0x2E:["クラウンカジノ","Grate Guy's Casino"],0x31:["マシュマロの国","Nimbus Land"],0x32:["バーレル火山","Barrel Volcano"],0x04:["クッパ城","Bowser's Keep"],0x34:["ヨースター島","Yo'ster Isle"],0x35:["パイプダンジョン","Pipe Vault"],0x17:["パイプダンジョン","Pipe Vault"],0x1E:["メリー・マリー村","Marrymore"],0x23:["カントリーロード","Land's End"],0x36:["炭坑","Moleville Mines"],0x37:["武器工場","Weapon World (Factory)"]}
SPEN=['Jump','Fire Orb','Super Jump','Super Flame','Ultra Jump','Ultra Flame','Therapy','Group Hug','Sleepy Time','Come Back','Mute','Psych Bomb','Terrorize','Poison Gas','Crusher','Bowser Crush','Geno Beam','Geno Boost','Geno Whirl','Geno Blast','Geno Flash','Thunderbolt','HP Rain','Psychopath','Shocker','Snowy','Star Rain']
spells=[[''.join(G.get(x,'?') for x in b[0x3A137F+15*i+1:0x3A137F+15*i+11]),SPEN[i]] for i in range(27)]; assert spells[2][0]=='スーパージャンプ'
let=[]
for r in range(8):
    row=[]
    for x in chart.R[r].split(): row.append(int(x,16))
    let.append(row)
D=dict(items=items,shops=shops,grow=grow,bonus=bonus,spell=sp,exp=exp,spells=spells,presets=presets,setups=S,fresh=enc(fresh,bytes(0x7FC)),places=places,letH=chart.H,letK=chart.K,let=let)
if __name__=='__main__':
    # growth order check with presets (each level change = growth + one bonus)
    bad={}
    for c in range(5):
        prv=P[0][1][20*c:20*c+20]
        for n,d in P:
            r=d[20*c:20*c+20]
            if r[0]!=prv[0]:
                tot=[0]*5; poss={(0,0,0)}
                for l in range(prv[0]+1,r[0]+1):
                    g=grow[c][l-2]; q=bonus[c][l-2]; tot=[a+x for a,x in zip(tot,g)]
                    poss={(p0+(q[0] if k==0 else 0),p1+(q[1]*16+q[2] if k==1 else 0),p2+(q[3]*16+q[4] if k==2 else 0)) for p0,p1,p2 in poss for k in range(3)}
                df=[(r[3]|r[4]<<8)-(prv[3]|prv[4]<<8)]+[r[6+i]-prv[6+i] for i in range(4)]; e=[a-x for a,x in zip(df,tot)]
                if (e[0],e[1]*16+e[2],e[3]*16+e[4]) not in poss: bad.setdefault(c,[]).append((n[:3],prv[0],r[0],e))
            prv=r
    print('level-ups that do not fit the tables:',bad)
    js='const DATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
    print('data size',len(js.encode()),'presets',sum(len(x[1]) for x in presets))
    core=open(H+'/src/core.js',encoding='utf8').read(); page=open(H+'/src/page.html',encoding='utf8').read()
    # data goes out one entry per line so that the file stays readable
    lines='const DATA={\n'+',\n'.join('%s:%s'%(json.dumps(k),json.dumps(v,ensure_ascii=False,separators=(',',':')) if k!='presets' else '[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in v)+']') for k,v in D.items())+'};'
    out=page.replace('/*DATA*/',lines).replace('/*CORE*/',core)
    open(H+'/web/index.html','w',encoding='utf8',newline='\n').write(out); print('page',len(out.encode()))
