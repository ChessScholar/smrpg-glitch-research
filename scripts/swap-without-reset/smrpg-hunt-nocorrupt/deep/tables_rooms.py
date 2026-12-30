# per-room sizes of lists filled at room load (JP ROM data)
import sys,collections
sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
from da import r
import json,os
u=lambda a:r[a]|r[a+1]<<8
D=0x1D0000
names=json.load(open('C:/SMRPG/smrpg-hunt-nocorrupt/scripts/names.json')).get('LevelNames',[])
def nm(n): return names[n] if n<len(names) else ''
def span(ptr,bank,n): return bank+u(ptr+2*n),bank+u(ptr+2*n+2)
def exits(n):                      # C9:6CBC
    s,e=span(D+u(D+0x34),D,n) ; out=[]
    while s!=e and s<e:
        b1=r[s+1]; one=not b1&0x80; short=b1&0x40
        ln=1 if one else ((r[s+5] if short else r[s+8])&0x7f)+1
        out.append((ln,r[s:s+9])); s+=(5 if short else 8)+(0 if one else 1)
    return out
def fields(n):                     # C9:6DFA
    s,e=span(0x20E000,0x200000,n); out=[]
    if s==e: return out,None
    s+=1
    if s==e: return out,None
    ent=u(s)&0xFFF; s+=2
    while s!=e and s<e:
        b1=r[s+1]; one=not b1&0x80; ln=1 if one else (r[s+5]&0x7f)+1
        out.append((ln,r[s:s+6])); s+=5+(0 if one else 1)
    return out,ent
def room(n):                       # C0:1AE0 record at DD:(0030)+18n
    p=D+u(D+0x30)+18*n; m=u(p)&0x1FF; q=D+u(D+0x32)+15*m; return p,q
if __name__=='__main__':
    print('ptr words DD:0030..',[('%02X'%k,'%04X'%u(D+k)) for k in range(0x30,0x40,2)])
    T=[]
    for n in range(511):
        ex=exits(n); fl,en=fields(n); c=sum(l for l,_ in ex)+sum(l for l,_ in fl)
        T.append((c,n,len(ex),len(fl)))
    T.sort(reverse=True); print('trigger cells (cap 144 before 7F:F760 code):'); [print(t,nm(t[1])) for t in T[:14]]
    ta=[];pa=[]
    for n in range(511):
        p,q=room(n); a=r[p+0xF]; b=r[p+0x10]
        if a:
            s=D+u(D+u(D+0x3C)+2*(a-1)); e=D+u(D+u(D+0x3C)+2*(a-1)+2)
            ta.append(((e-s-1)/5,n,a))
        if b:
            s=D+u(D+u(D+0x3E)+2*(b-1)); e=D+u(D+u(D+0x3E)+2*(b-1)+2); k=0; t=s
            while t<e:
                k+=1; t+=3+(1 if (r[t]>>5)&3==1 else 0)
            pa.append((k,n,b,t==e))
    print('tile anims per room, room for 6 (0100-0153):',sorted(ta,reverse=True)[:8],'non-integer',[x for x in ta if x[0]!=int(x[0])])
    print('palette anims per room, room for 8 (0158-01D7):',sorted(pa,reverse=True)[:12],'bad end',[x for x in pa if not x[3]])
