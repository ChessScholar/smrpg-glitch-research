# irq_window.py: rough length of the unsafe window of one C2:B2C6 call (from after STA $44 at B2C8 to LDA $46 at B2D8), in CPU cycles, by following the straight path
import sys; sys.path.insert(0,'../scripts')
import modules_lib as L
M=L.Map(lambda a:True)
CY={'imp':2,'immM':2,'immX':2,'dp':3,'abs':4,'long':5,'rel':3}
def run(pc,m,x,stop,skip={}):
    n=0;c=0;st=[]
    while pc!=stop and n<400:
        op,mn,mode,ln,v=M.ins(pc,m,x); n+=1
        k=CY.get(mode,3 if mode=='rel' else 2 if mode=='imm8' else 4); 
        if mn in('PHA','PHX','PHY','PHB','PHP','PHD'): k=3+(1 if mn in('PHX','PHY') and not x else 0)
        if mn in('PLA','PLX','PLY','PLB','PLP','PLD'): k=4+(1 if mn in('PLX','PLY') and not x else 0)
        if mn in('LDX','STX','LDY','STY') and not x: k+=1
        if mn in('LDA','STA','ADC') and not m and mode!='imp': k+=1
        if mn in('JSR','RTS','RTL'): k=6
        if mn=='JSL': k=8
        c+=k; nx=pc+1+ln
        if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
        if mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
        if mn=='PHP': st.append(('P',m,x))
        if mn=='PLP':
            _,m,x=[s for s in st if s[0]=='P'][-1]; st.remove(('P',m,x))
        if mn in('JSR','JSL'): st.append(('R',nx)); nx=v if mn=='JSL' else (pc&0xFF0000)|v
        elif mn in('RTS','RTL'): 
            r=[s for s in st if s[0]=='R'][-1]; st.remove(r); nx=r[1]
        elif mn=='BRA': nx=nx+(v-256 if v>127 else v)
        elif mn=='BEQ' and pc==0xC00019: nx=nx+v   # service 1
        elif pc in(0xC00016,): pass
        pc=nx
    return n,c,hex(pc)
print('whole window',run(0xC2B2CA,0,0,0xC2B2D8))
print('up to the service number read at C0:0014',run(0xC2B2CA,0,0,0xC00014))
print('up to the limit read at C0:005A',run(0xC2B2CA,0,0,0xC0005A))
