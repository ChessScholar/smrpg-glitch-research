import collections,sys
from expmodel import *
S='../../smrpg-glitch-fuzzer/states/'
P={'2 Mallows':[0,4,4],5:[0,4,3,2,1],6:[0,4,3,2,1,4],7:[0,4,3,2,1,4,3],8:[0,4,3,2,1,4,3,2],9:[0,4,3,2,1,4,3,2,1],'9 Mario last':[0,4,3,2,1,0,0,0,0],'9 Mallow last':[0,4,3,2,1,3,2,1,4],'9 Bowser last':[0,4,3,2,1,4,3,1,2],'9 Geno last':[0,4,3,2,1,4,1,2,3]}
def region(o):
    if o<0x64: return '%s+%X'%(NAMES[o//20],o%20)
    for lo,hi,n in ((0x64,0x82,'gear slot'),(0x82,0xA0,'item slot'),(0xA0,0xAF,'key slot')):
        if lo<=o<hi: return '%s %d'%(n,o-lo+1)
    return {0xAF:'coins lo',0xB0:'coins hi',0xB1:'FP',0xB2:'max FP',0xB3:'frog lo',0xB4:'frog hi'}.get(o,'F8%02X'%o if o<256 else 'F800+%X'%o)
def go(tag,st,party,exp,frame=None,tail=None):
    w,i=read_state(S+st); n=len(party); i[0x32]=n; i[0x33:0x33+n]=bytes(party); i[0x3f]=3
    if n<12: i[0x33+n:0x3f]=bytes(0x3f-0x33-n)
    if tail: i[0x40:0x40+len(tail)]=tail
    if frame is not None: i[0x40]=frame&255; i[0x41]=frame>>8
    w0=bytes(w); lv,c,end,ids=run(tag,w,i,exp)
    ch=[(a-0x1F800,w0[a],w[a]) for a in range(0x1F800,0x20000) if w[a]!=w0[a]]
    lo=[(a,w0[a],w[a]) for a in range(0x836,0xC00) if w[a]!=w0[a]]
    return lv,c,end,ids,ch,lo
if __name__=='__main__':
    for tag in ('JP','US'):
        for st in ('050',) :
            b=read_state(S+'JP_050b1_1.st')[1][0x40:0x84]
            f='%s_%s.st'%(tag,st); print('==',f,'EXP won = 30, frame count 0x0152')
            for k,p in P.items():
                lv,c,end,ids,ch,lo=go(tag,f,p,30,0x152,b)
                print(k,'| loop count',c,end,'| level ups',len(lv),'|',' '.join('%s:%02X>%02X'%(region(o),x,y) for o,x,y in ch)[:330],'| 7E past 0836:',len(lo))
