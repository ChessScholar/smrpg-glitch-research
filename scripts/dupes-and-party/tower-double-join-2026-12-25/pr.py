import glob,os
D="C:/SMRPG/glitch-research/save-reset-2026-12-24/"
def slots(p):
    b=open(p,'rb').read(); out=[]
    for k in range(4):
        s=b[0x800*k:0x800*k+0x800]
        if s[0]==0xFF: continue
        out.append((k+1,s,(sum(s[:0x7FC])&0xFFFF)^0xFFFF==(s[0x7FC]|s[0x7FD]<<8)))
    return b,out
if __name__=='__main__':
    for f in ('corner-routine-015-alone/card_ON.bin','corner-routine-015-alone/start_card_sloppy.bin'):
        b,sl=slots(D+f); print(f,len(b),'7FE %02X 7FF %02X FFE %02X'%(b[0x7FE],b[0x7FF],b[0xFFE]))
        for k,s,ok in sl: print('  slot',k,ok,'size',s[0x3C2],s[0x3C3:0x3C8].hex(),'coins',s[0xAF]|s[0xB0]<<8,'room %02X%02X'%(s[0x3C1],s[0x3C0]),'3D4 %02X'%s[0x3D4],'59C %02X'%s[0x59C],'sum',sum(s[:0x7FC])&0xFFFF)
        A=[s for _,s,_ in sl]
        for i in range(len(A)):
            for j in range(i+1,len(A)):
                if A[i]!=A[j]: print('  diff',sl[i][0],sl[j][0],' '.join('%03X:%02X>%02X'%(q,A[i][q],A[j][q]) for q in range(0x7FE) if A[i][q]!=A[j][q]))
