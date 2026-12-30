from da import r
w=lambda a:r[a]|r[a+1]<<8
LN={0:2,1:1,2:3,3:3,4:3,5:2,6:2,7:1,8:6,9:4,0xA:2,0xB:2,0xC:1,0xD:1,0xE:1,0xF:2}
NM={0:'fade',1:'fadeout',2:'hold+wait',3:'waitbtn',4:'PRESS',5:'wait',6:'text',7:'clr',8:'spr',9:'move',0xA:'on',0xB:'off',0xC:'waittext',0xD:'waitA',0xE:'END',0xF:'CURSOR='}
print('op16+',['%04X'%w(0x37385+2*i) for i in range(14,20)])
for s in range(5):
    p=w(0x3DDFA+2*s); o=[]
    for _ in range(200):
        op=r[0x30000+p]
        if op not in LN: o.append('??%02X'%op); break
        a=r[0x30001+p:0x30000+p+LN[op]]
        if op not in(8,9,0xA,0xB): o.append(NM[op]+' '+a.hex())
        p+=LN[op]
        if op==0xE: break
    print(s,' | '.join(o))
