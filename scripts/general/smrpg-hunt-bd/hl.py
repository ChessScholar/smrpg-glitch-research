# walk each command handler in the ROM with M/X tracking; report every way $60 changes before it goes back to the main loop
import sys
from d65 import OPS
from paths import ROMS
SZ={'imp':1,'acc':1,'dp':2,'dp,x':2,'dp,y':2,'(dp)':2,'(dp,x)':2,'(dp),y':2,'[dp]':2,'[dp],y':2,'sr':2,'(sr),y':2,'abs':3,'abs,x':3,'abs,y':3,'(abs)':3,'(abs,x)':3,'[abs]':3,'long':4,'long,x':4,'rel':2,'rell':3,'mv':3,'imm8':2}
def walk(t,h,loop,done,lim=None,note=None):
    b=open(ROMS[t],'rb').read()[0x20000:0x30000]; out=set(); seen=set(); Q=[(h,0,0,None,0)]
    while Q:
        pc,m,x,a,add=Q.pop()
        while True:
            if (pc,m,x,a,add) in seen or len(seen)>6000: break
            seen.add((pc,m,x,a,add))
            if pc==loop: out.add(('wait' if add==0 else 'next',add)); break
            if loop-0x10<=pc<loop-2: out.add(('next',add)); break
            if pc in done: out.add(('exit%04X'%pc,add)); break
            mn,mode=OPS[b[pc]]
            n={'immM':3-m,'immX':3-x}.get(mode) or SZ.get(mode)
            if n is None: out.add(('?mode '+mode,pc)); break
            arg=b[pc+1] if n==2 else b[pc+1]|b[pc+2]<<8 if n>=3 else None
            nx=(pc+n)&0xFFFF
            if mn=='REP': m&=~(arg>>5&1); x&=~(arg>>4&1)
            elif mn=='SEP': m|=arg>>5&1; x|=arg>>4&1
            elif mn=='LDA': a='S' if (mode=='dp' and arg==0x60) else ('V%04X'%pc if mode in('[dp],y','[dp]') and arg==0x60 else None)
            elif mn=='ADC' and a is not None: a=('S+%d'%arg if a=='S' and mode=='immM' else a+'+?')
            elif mn=='INC' and mode=='acc' and a is not None: a={'S':'S+1'}.get(a,a if not a.startswith('S+') else 'S+%d'%(int(a[2:])+1) if a[2:].isdigit() else a+'+1')
            elif mn=='INC' and mode=='dp' and arg==0x60: add=add+1 if isinstance(add,int) else add
            elif mn=='STA' and mode=='dp' and arg==0x60:
                if a and a.startswith('S+') and a[2:].isdigit() and isinstance(add,int): add+=int(a[2:])
                else: add='SET(%s)@%04X'%(a,pc)
                a=None
            elif mn in('PLA','TXA','TYA','XBA','AND','SBC','ORA','EOR','ASL','LSR','TDC','TSC') : a=None if mn!='AND' else a
            if mn in('BRA','BRL'): 
                d=arg-256 if mode=='rel' and arg>127 else arg-65536 if mode=='rell' and arg>32767 else arg; pc=(nx+d)&0xFFFF; continue
            if mode=='rel':
                d=arg-256 if arg>127 else arg; Q.append(((nx+d)&0xFFFF,m,x,a,add))
            if mn=='JMP':
                if mode=='abs': pc=arg; continue
                if mode=='(abs,x)' and lim:
                    k=0; tg=[]
                    while True:
                        v=b[arg+2*k]|b[arg+2*k+1]<<8
                        if not (lim[0]<=v<lim[1]) or arg+2*k in tg: break
                        tg.append(v); k+=1
                        if arg+2*k>=min([v for v in tg if v>arg] or [0xFFFF]): break
                    if note is not None: note.append((pc,arg,len(tg)))
                    for v in tg: Q.append((v,m,x,None,add))
                    if not tg: out.add(('jmp?',pc))
                    break
                out.add(('jmp'+mode,pc)); break
            if mn=='JML': out.add(('jml',pc)); break
            if mn in('RTS','RTL','RTI'): out.add((mn,add)); break
            if mn in ('JSR','JSL'): a=None
            pc=nx
    return out
def table(t):
    base,loop={'US':(0xD3D,0xC5F),'JP':(0xD31,0xC53)}[t]; b=open(ROMS[t],'rb').read()[0x20000:0x30000]
    H=[b[base+2*i]|b[base+2*i+1]<<8 for i in range(0xE7)]; st=sorted(set(H)); R={}
    for i,h in enumerate(H):
        nx=min([a for a in st if a>h] or [0x7FFF]); note=[]
        R[i]=(walk(t,h,loop,(),(h,nx),note),note)
    return R
if __name__=='__main__':
    import struct
    A=[struct.unpack_from('<I',open('../../LAZYSHELL++.exe','rb').read(),0x481f28+4*k)[0] for k in range(256)]
    R=table(sys.argv[1]); RJ=table('JP'); same=[];bad=[]
    for i,(r,n) in R.items():
        ok=r==RJ[i][0] or sorted((k,str(v)) for k,v in r if k!='x')==sorted((k,str(v)) for k,v in RJ[i][0])
        L=sorted({v for k,v in r if k=='next'},key=str); o=[(k,v if isinstance(v,(str)) else hex(v)) for k,v in r if k not in('next','wait')]
        if L==[A[i]] and not o: same.append('%02X:%d'%(i,A[i]))
        else: bad.append('%02X LS%d rom%s%s%s'%(i,A[i],L,' other%s'%o if o else '',' tab%s'%[(hex(a),c) for a,b_,c in n] if n else ''))
    print('ROM and Lazy Shell agree:',len(same)); print('look at:',len(bad)); print('\n'.join(bad))
