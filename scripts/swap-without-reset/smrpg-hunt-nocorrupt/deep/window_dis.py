# flow-aware 65816 disassembler: python window_dis.py C0084D[:mx][,C0...] [--deep N] : follows branches inside one routine, tracks SEP/REP
import sys,os,struct
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts'))
from paths import ROMS
r=open(ROMS['JP'],'rb').read()
if len(r)%0x8000==0x200: r=r[0x200:]
M={}
T="""00 BRK i 01 ORA (d,x) 02 COP i 03 ORA s 04 TSB d 05 ORA d 06 ASL d 07 ORA [d] 08 PHP 09 ORA #m 0A ASL 0B PHD 0C TSB a 0D ORA a 0E ASL a 0F ORA l
10 BPL r 11 ORA (d),y 12 ORA (d) 13 ORA (s),y 14 TRB d 15 ORA d,x 16 ASL d,x 17 ORA [d],y 18 CLC 19 ORA a,y 1A INC 1B TCS 1C TRB a 1D ORA a,x 1E ASL a,x 1F ORA l,x
20 JSR a 21 AND (d,x) 22 JSL l 23 AND s 24 BIT d 25 AND d 26 ROL d 27 AND [d] 28 PLP 29 AND #m 2A ROL 2B PLD 2C BIT a 2D AND a 2E ROL a 2F AND l
30 BMI r 31 AND (d),y 32 AND (d) 33 AND (s),y 34 BIT d,x 35 AND d,x 36 ROL d,x 37 AND [d],y 38 SEC 39 AND a,y 3A DEC 3B TSC 3C BIT a,x 3D AND a,x 3E ROL a,x 3F AND l,x
40 RTI 41 EOR (d,x) 42 WDM i 43 EOR s 44 MVP mv 45 EOR d 46 LSR d 47 EOR [d] 48 PHA 49 EOR #m 4A LSR 4B PHK 4C JMP a 4D EOR a 4E LSR a 4F EOR l
50 BVC r 51 EOR (d),y 52 EOR (d) 53 EOR (s),y 54 MVN mv 55 EOR d,x 56 LSR d,x 57 EOR [d],y 58 CLI 59 EOR a,y 5A PHY 5B TCD 5C JML l 5D EOR a,x 5E LSR a,x 5F EOR l,x
60 RTS 61 ADC (d,x) 62 PER rl 63 ADC s 64 STZ d 65 ADC d 66 ROR d 67 ADC [d] 68 PLA 69 ADC #m 6A ROR 6B RTL 6C JMP (a) 6D ADC a 6E ROR a 6F ADC l
70 BVS r 71 ADC (d),y 72 ADC (d) 73 ADC (s),y 74 STZ d,x 75 ADC d,x 76 ROR d,x 77 ADC [d],y 78 SEI 79 ADC a,y 7A PLY 7B TDC 7C JMP (a,x) 7D ADC a,x 7E ROR a,x 7F ADC l,x
80 BRA r 81 STA (d,x) 82 BRL rl 83 STA s 84 STY d 85 STA d 86 STX d 87 STA [d] 88 DEY 89 BIT #m 8A TXA 8B PHB 8C STY a 8D STA a 8E STX a 8F STA l
90 BCC r 91 STA (d),y 92 STA (d) 93 STA (s),y 94 STY d,x 95 STA d,x 96 STX d,y 97 STA [d],y 98 TYA 99 STA a,y 9A TXS 9B TXY 9C STZ a 9D STA a,x 9E STZ a,x 9F STA l,x
A0 LDY #x A1 LDA (d,x) A2 LDX #x A3 LDA s A4 LDY d A5 LDA d A6 LDX d A7 LDA [d] A8 TAY A9 LDA #m AA TAX AB PLB AC LDY a AD LDA a AE LDX a AF LDA l
B0 BCS r B1 LDA (d),y B2 LDA (d) B3 LDA (s),y B4 LDY d,x B5 LDA d,x B6 LDX d,y B7 LDA [d],y B8 CLV B9 LDA a,y BA TSX BB TYX BC LDY a,x BD LDA a,x BE LDX a,y BF LDA l,x
C0 CPY #x C1 CMP (d,x) C2 REP i C3 CMP s C4 CPY d C5 CMP d C6 DEC d C7 CMP [d] C8 INY C9 CMP #m CA DEX CB WAI CC CPY a CD CMP a CE DEC a CF CMP l
D0 BNE r D1 CMP (d),y D2 CMP (d) D3 CMP (s),y D4 PEI d D5 CMP d,x D6 DEC d,x D7 CMP [d],y D8 CLD D9 CMP a,y DA PHX DB STP DC JML [a] DD CMP a,x DE DEC a,x DF CMP l,x
E0 CPX #x E1 SBC (d,x) E2 SEP i E3 SBC s E4 CPX d E5 SBC d E6 INC d E7 SBC [d] E8 INX E9 SBC #m EA NOP EB XBA EC CPX a ED SBC a EE INC a EF SBC l
F0 BEQ r F1 SBC (d),y F2 SBC (d) F3 SBC (s),y F4 PEA a F5 SBC d,x F6 INC d,x F7 SBC [d],y F8 SED F9 SBC a,y FA PLX FB XCE FC JSR (a,x) FD SBC a,x FE INC a,x FF SBC l,x"""
import re
toks=T.split(); i=0
hexs=re.compile('^[0-9A-F]{2}$')
while i<len(toks):
    op=int(toks[i],16); mn=toks[i+1]; md=''
    if i+2<len(toks) and not (hexs.match(toks[i+2]) and int(toks[i+2],16)==op+1): md=toks[i+2]; i+=3
    else: i+=2
    M[op]=(mn,md)
assert len(M)==256
def one(a,m,x):
    o=a-0xC00000; op=r[o]; mn,md=M[op]; b=r[o+1:o+5]
    w=b[0]|b[1]<<8; l=w|b[2]<<16
    if md=='': return 1,mn,'',None
    if md in('i',): return 2,mn,'#$%02X'%b[0],None
    if md=='#m' or md=='#x':
        f=m if md=='#m' else x
        return (2,mn,'#$%02X'%b[0],None) if f else (3,mn,'#$%04X'%w,None)
    if md=='r':
        t=(a&0xFF0000)|((a+2+struct.unpack('b',b[:1])[0])&0xFFFF); return 2,mn,'$%06X'%t,t
    if md=='rl':
        t=(a&0xFF0000)|((a+3+struct.unpack('<h',b[:2])[0])&0xFFFF); return 3,mn,'$%06X'%t,t
    if md=='mv': return 3,mn,'src $%02X dst $%02X'%(b[1],b[0]),None
    if md[0]=='a': return 3,mn,'$%04X'%w+md[1:],((a&0xFF0000)|w) if mn in('JSR','JMP') and md=='a' else None
    if md in('(a)','(a,x)','[a]'): return 3,mn,md.replace('a','$%04X'%w),None
    if md[0]=='l': return 4,mn,'$%06X'%l+md[1:],l if mn in('JSL','JML') else None
    if md=='s' : return 2,mn,'$%02X,s'%b[0],None
    if md=='(s),y': return 2,mn,'($%02X,s),y'%b[0],None
    return 2,mn,md.replace('d','$%02X'%b[0]),None
def flow(start,m=1,x=0,limit=4000,stop=()):
    """returns {addr:(len,mn,arg,target,m,x)} of one routine (branches and local JMP followed), list of calls"""
    seen={}; todo=[(start,m,x)]; calls=[]
    while todo and len(seen)<limit:
        a,m,x=todo.pop()
        ph=[]
        while a not in seen and len(seen)<limit:
            if not 0xC00000<=a<=0xFFFFFF: break
            n,mn,arg,t=one(a,m,x); seen[a]=(n,mn,arg,t,m,x)
            if mn=='SEP': v=int(arg[2:],16); m|=(v>>5)&1; x|=(v>>4)&1
            elif mn=='REP': v=int(arg[2:],16); m&=~(v>>5)&1; x&=~(v>>4)&1
            elif mn=='PHP': ph.append((m,x))
            elif mn=='PLP' and ph: m,x=ph.pop()
            if mn in('JSR','JSL') : calls.append((a,mn,arg,t,m,x))
            if mn in('BPL','BMI','BVC','BVS','BCC','BCS','BNE','BEQ'): todo.append((t,m,x))
            if mn in('BRA','BRL') or (mn in('JMP','JML') and t): a=t; continue
            if mn in('RTS','RTL','RTI','JMP','JML','STP','BRK'): break
            a+=n
    return seen,calls
def show(start,m=1,x=0,limit=4000,cols=3):
    s,c=flow(start,m,x,limit); out=[]; prev=None
    for a in sorted(s):
        n,mn,arg,t,mm,xx=s[a]
        out.append(('--' if prev is not None and prev!=a else '')+'%02X:%04X %s %s'%(a>>16,a&0xffff,mn,arg)); prev=a+n
    return out
if __name__=='__main__':
    lim=4000
    args=sys.argv[1:]
    if '--lim' in args: k=args.index('--lim'); lim=int(args[k+1]); del args[k:k+2]
    for a in args:
        p=a.split(':'); m=int(p[1][0]) if len(p)>1 else 1; x=int(p[1][1]) if len(p)>1 else 0
        o=show(int(p[0],16),m,x,lim); print('== %s  (%d instr)'%(a,len(o)))
        k=(len(o)+3)//4
        for i in range(k): print('  '.join(q.ljust(30) for q in o[i::k]))
