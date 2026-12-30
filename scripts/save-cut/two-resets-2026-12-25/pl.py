import glob,os,json
P='C:/SMRPG/Super Mario RPG (V1.0) (J)/'
L=json.load(open('C:/SMRPG/smrpg-hunt-early3/scripts/names.json'))['LevelNames']
S={}
for f in sorted(glob.glob(P+'0*.srm')):
    b=open(f,'rb').read()
    for k in range(4):
        s=b[k*0x800:k*0x800+0x7FE]
        if s[0]!=255 and (sum(s[:0x7FC])&0xFFFF)^0xFFFF==(s[0x7FC]|s[0x7FD]<<8): S.setdefault(os.path.basename(f)[:3],s)
N='MPBGm'  # Mario Peach Bowser Geno mallow
size=lambda s:s[0x3C2]
party=lambda s:''.join(N[x] if x<5 else '?' for x in s[0x3C3:0x3C3+s[0x3C2]])
room=lambda s:s[0x3C0]|s[0x3C1]<<8
fl=lambda s,a,b:s[0x3F0+a-0x7000]>>b&1
US=2.494
