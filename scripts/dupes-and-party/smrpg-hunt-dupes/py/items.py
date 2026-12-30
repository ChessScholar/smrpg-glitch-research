import sys,os; sys.path.insert(0,'C:/SMRPG/smrpg-calculator/py')
import build as B
I=B.items
if __name__=='__main__':
    for n,l in B.shops:
        if 'Monstro' in n or 'Seaside Town, items' in n: print(n,[(hex(i),I[i]) for i in l])
    for i in I:
        if i>=0x60: print(hex(i),255-i,I[i])
    def show(b):
        f=lambda a,c:[(hex(x),I[x][0],I[x][1]) if x in I else hex(x) for x in b[a:c] if x!=255]
        print('LV',[b[20*c] for c in range(5)],'coins',b[0xAF]|b[0xB0]<<8,'frog',b[0xB3],'FP',b[0xB1:0xB3].hex()); print(' gear',f(0x64,0x82)); print(' item',f(0x82,0xA0)); print(' key',f(0xA0,0xAF)); print(' BD-CE',b[0xBD:0xCF].hex(' '))
    for n,d in B.P:
        if n[:3] in('029','030','031'): print(n); show(d)
    for f in('U_O.bin','U_N.bin'): print(f); show(open(B.H+'/in/'+f,'rb').read())
