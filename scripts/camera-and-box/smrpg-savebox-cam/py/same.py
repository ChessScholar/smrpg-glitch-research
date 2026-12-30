"""whole-save comparison: which bytes differ between saves whose camera is the low-box camera"""
import pickle,sys,os
from collections import Counter
for n in ['010_M_ULDUR','04A_M_DRURDR','1E5_M_RUDUU','03E_M_RULU','0E3_MD_DLL','13D_M_DLDURR','12D_L_RLUDL','151_MD__uLURR']:
    fn='../out/v_%s.pkl'%n
    if not os.path.exists(fn): print('no',n); continue
    a,R=pickle.load(open(fn,'rb')); S=[r[3] for r in R if r[0]=='ok']; low=[s for s in S if (s[0x3D4]|s[0x3D5]<<8) in range(0)]
    base=min(s[0x3D4]|s[0x3D5]<<8 for s in S); S=[s for s in S if (s[0x3D4]|s[0x3D5]<<8)-base<=9]
    D=Counter(i for s in S for i in range(0x7FC) if s[i]!=S[0][i]); sums=Counter((sum(s[:0x7FC])-s[0x3D4])&0xFFFF for s in S)
    print(n,len(S),'saves hit at the lowest box; differing bytes',{'%03X'%k:v for k,v in sorted(D.items())},'| totals without 3D4:',dict(sums))
