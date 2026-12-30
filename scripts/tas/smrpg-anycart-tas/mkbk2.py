import zipfile,json
R='.'; L=[l.rstrip('\n')[4:16] for l in open('kggg.inp')][:16417]
M='UDLRsSYBXAlr'; src=open('kggg.inp').read()
lines=['|    0,..|%s|'%l for l in L]+[l.rstrip('\n') for l in open('tail.inp')]
assert all(len(x)==len(lines[0]) for x in lines),set(map(len,lines))
c=json.load(open('private_config.ini',encoding='utf-8-sig')); s=c['CoreSyncSettings']['BizHawk.Emulation.Cores.Nintendo.BSNES.SubBsnesCore']
key='LogKey:#Reset Instruction|Reset|Power|#P1 Up|P1 Down|P1 Left|P1 Right|P1 Select|P1 Start|P1 Y|P1 B|P1 X|P1 A|P1 L|P1 R|'
h={'MovieVersion':'BizHawk v2.0.0','Author':'ChessScholar','Core':'SubBSNESv115+','Platform':'SNES','emuVersion':'Version 2.11.1','OriginalEmuVersion':'Version 2.11.1','GameName':'Super Mario RPG (Japan)','SHA1':'A9CD97041C4F8ACF135D1FFB0A172748B5B976DE','BoardName':'SA1-RAM','rerecordCount':'0'}
out='movies/SMRPG_JP_Factory_first_save.bk2'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('BizState 1.0','3\r\n'); z.writestr('BizVersion.txt','Version 2.11.1\r\n')
    z.writestr('Header.txt',''.join('%s %s\r\n'%kv for kv in h.items())); z.writestr('Comments.txt','\r\n'); z.writestr('Subtitles.txt','\r\n')
    z.writestr('SyncSettings.json',json.dumps({'o':s},separators=(',',':'))); z.writestr('Input Log.txt','[Input]\r\n'+key+'\r\n'+''.join(l+'\r\n' for l in lines)+'[/Input]\r\n')
assert sum('r' in l[:9] for l in lines)==1
print(len(lines),'frames',[ (i+1,l) for i,l in enumerate(lines) if 'r' in l[:9] or 'P' in l[:9]],len([1 for l in lines if l[8]=='P']))
