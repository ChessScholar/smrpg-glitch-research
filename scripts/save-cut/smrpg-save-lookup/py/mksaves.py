# Collects every known save into data/saves.json (55 presets + saves from the known setups). Reads only, never writes to a card.
import glob,os,json,base64
S=r'C:\SMRPG'; G=r'C:\SMRPG\glitch-research'
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ok(d): return (sum(d[:0x7FC])&0xFFFF)^0xFFFF==d[0x7FC]|d[0x7FD]<<8
out=[]
def add(key,desc,step,f,slot=0,kind='setup'):
    b=open(f,'rb').read()[slot*0x800:slot*0x800+0x800]
    if len(b)<0x7FE: raise SystemExit('short '+f)
    b=b[:0x7FE]; assert ok(b),(key,f)
    out.append(dict(key=key,desc=desc,step=step,kind=kind,data=base64.b64encode(b).decode()))
for f in sorted(glob.glob(S+r'\saves\*.srm')):
    n=os.path.basename(f)[:-4]; add(n[:3],n[4:],int(n[:3]),f,0,'preset')
R=G+r'\save-reset-2026-12-24'
add('15a',"015 saved at Mario's Pad before Bowser joins (829 coins)",15.1,R+r'\marios-pad-015-alone\card_pad.bin',1)
add('15b',"015 saved at Mario's Pad after Bowser joins, trade done (760 coins)",15.5,R+r'\marios-pad-015-alone\card_pad.bin',0)
add('15t','015 at the Moleville inn, trade done (804 coins)',15.1,R+r'\moleville-012-015\MOLEVILLE_12_15_READY.srm',1)
add('16t','016 at the Moleville inn, trade done (822 coins)',16.1,R+r'\earlier-start-012-2026-12-25\card_after_setup_run1.bin',3)
add('12c','012 at the Moleville inn, corner routine',12.1,R+r'\earlier-start-012-2026-12-25\card_after_setup_run1.bin',1)
add('ngA','New Game route, before Bowser (554 coins)',14.6,R+r'\new-game-no-presets-2026-12-25\card_new_game_two_saves.bin',1)
add('ngB','New Game route, after Bowser, trade done (507 coins)',15.6,R+r'\new-game-no-presets-2026-12-25\card_new_game_two_saves.bin',2)
add('2t','002 after shopping, Mushroom Kingdom inn (181 coins)',2.1,S+r'\smrpg-hunt-kero\guide\EARLY_READY.srm',0)
add('11t','011 with three items thrown away',11.1,S+r'\smrpg-hunt-kero\guide\KERO_READY.srm',0)
add('4t','004 with the Wallet thrown away',4.1,S+r'\smrpg-hunt-kero\guide\KERO_READY.srm',1)
add('m1','001 before Mallow joins, Mushroom Kingdom inn',1.1,G+r'\save-duplication-2026-12-26\cards\mallow1.bin',0)
add('m2','001 after Mallow joins, Mushroom Kingdom inn',1.2,G+r'\save-duplication-2026-12-26\cards\mallow1.bin',1)
add('MO','030 in Monstro Town before the gifts (215 coins)',30.1,S+r'\smrpg-calculator\in\U_O.bin')
add('MN','030 in Monstro Town after the gifts (515 coins)',30.2,S+r'\smrpg-calculator\in\U_N.bin')
add('L1','053 before the two cloud boxes (edited start)',53.1,G+r'\save-duplication-2026-12-26\cards\lazy1.bin',0)
add('L2','053 after the two cloud boxes (edited start)',53.2,G+r'\save-duplication-2026-12-26\cards\lazy1.bin',1)
json.dump(out,open(H+'/data/saves.json','w'),indent=0); print(len(out),'saves')
