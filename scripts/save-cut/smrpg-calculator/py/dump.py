import glob,os,sys
D=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'')+'saves/'
P=[]
for f in sorted(glob.glob(D+'*.srm')):
    b=open(f,'rb').read()[:0x800]; P.append((os.path.basename(f)[:-4],b))
if __name__=='__main__':
    for n,b in P:
        ok=(sum(b[:0x7FC])&0xFFFF)^0xFFFF==b[0x7FC]|b[0x7FD]<<8
        print(n[:22].ljust(22),ok,'B1',b[0xB1:0xB5].hex(' '),'nm',b[0xB5:0xBD].hex(),'BD',b[0xBD:0xCF].hex(' '),'0F',[hex(b[20*k+15]) for k in range(5)],'c',b[0xAF]|b[0xB0]<<8)
    import collections
    # variance of CF..3C0
    v=[i for i in range(0xCF,0x3C0) if len({b[i] for _,b in P})>1]
    print('CF-3BF varying',[hex(i) for i in v][:60],len(v)); print(collections.Counter(P[0][1][0xCF:0x3C0]))
    v=[i for i in range(0x3C0,0x800) if len({b[i] for _,b in P})>1]; print('varying 3C0+',' '.join('%X'%i for i in v))
