# 65816 disassembler for SMRPG (SA-1, HiROM-style banks $C0-$FF -> file (bank-$C0)<<16)
import sys
OPS = {}
def _d(s):
    for line in s.strip().split('\n'):
        for item in line.split(';'):
            item = item.strip()
            if not item: continue
            op, mn, mode = item.split()
            OPS[int(op, 16)] = (mn, mode)
_d("""
00 BRK imm8;01 ORA (dp,x);02 COP imm8;03 ORA sr;04 TSB dp;05 ORA dp;06 ASL dp;07 ORA [dp];08 PHP imp;09 ORA immM;0A ASL acc;0B PHD imp;0C TSB abs;0D ORA abs;0E ASL abs;0F ORA long
10 BPL rel;11 ORA (dp),y;12 ORA (dp);13 ORA (sr),y;14 TRB dp;15 ORA dp,x;16 ASL dp,x;17 ORA [dp],y;18 CLC imp;19 ORA abs,y;1A INC acc;1B TCS imp;1C TRB abs;1D ORA abs,x;1E ASL abs,x;1F ORA long,x
20 JSR abs;21 AND (dp,x);22 JSL long;23 AND sr;24 BIT dp;25 AND dp;26 ROL dp;27 AND [dp];28 PLP imp;29 AND immM;2A ROL acc;2B PLD imp;2C BIT abs;2D AND abs;2E ROL abs;2F AND long
30 BMI rel;31 AND (dp),y;32 AND (dp);33 AND (sr),y;34 BIT dp,x;35 AND dp,x;36 ROL dp,x;37 AND [dp],y;38 SEC imp;39 AND abs,y;3A DEC acc;3B TSC imp;3C BIT abs,x;3D AND abs,x;3E ROL abs,x;3F AND long,x
40 RTI imp;41 EOR (dp,x);42 WDM imm8;43 EOR sr;44 MVP mv;45 EOR dp;46 LSR dp;47 EOR [dp];48 PHA imp;49 EOR immM;4A LSR acc;4B PHK imp;4C JMP abs;4D EOR abs;4E LSR abs;4F EOR long
50 BVC rel;51 EOR (dp),y;52 EOR (dp);53 EOR (sr),y;54 MVN mv;55 EOR dp,x;56 LSR dp,x;57 EOR [dp],y;58 CLI imp;59 EOR abs,y;5A PHY imp;5B TCD imp;5C JML long;5D EOR abs,x;5E LSR abs,x;5F EOR long,x
60 RTS imp;61 ADC (dp,x);62 PER rell;63 ADC sr;64 STZ dp;65 ADC dp;66 ROR dp;67 ADC [dp];68 PLA imp;69 ADC immM;6A ROR acc;6B RTL imp;6C JMP (abs);6D ADC abs;6E ROR abs;6F ADC long
70 BVS rel;71 ADC (dp),y;72 ADC (dp);73 ADC (sr),y;74 STZ dp,x;75 ADC dp,x;76 ROR dp,x;77 ADC [dp],y;78 SEI imp;79 ADC abs,y;7A PLY imp;7B TDC imp;7C JMP (abs,x);7D ADC abs,x;7E ROR abs,x;7F ADC long,x
80 BRA rel;81 STA (dp,x);82 BRL rell;83 STA sr;84 STY dp;85 STA dp;86 STX dp;87 STA [dp];88 DEY imp;89 BIT immM;8A TXA imp;8B PHB imp;8C STY abs;8D STA abs;8E STX abs;8F STA long
90 BCC rel;91 STA (dp),y;92 STA (dp);93 STA (sr),y;94 STY dp,x;95 STA dp,x;96 STX dp,y;97 STA [dp],y;98 TYA imp;99 STA abs,y;9A TXS imp;9B TXY imp;9C STZ abs;9D STA abs,x;9E STZ abs,x;9F STA long,x
A0 LDY immX;A1 LDA (dp,x);A2 LDX immX;A3 LDA sr;A4 LDY dp;A5 LDA dp;A6 LDX dp;A7 LDA [dp];A8 TAY imp;A9 LDA immM;AA TAX imp;AB PLB imp;AC LDY abs;AD LDA abs;AE LDX abs;AF LDA long
B0 BCS rel;B1 LDA (dp),y;B2 LDA (dp);B3 LDA (sr),y;B4 LDY dp,x;B5 LDA dp,x;B6 LDX dp,y;B7 LDA [dp],y;B8 CLV imp;B9 LDA abs,y;BA TSX imp;BB TYX imp;BC LDY abs,x;BD LDA abs,x;BE LDX abs,y;BF LDA long,x
C0 CPY immX;C1 CMP (dp,x);C2 REP imm8;C3 CMP sr;C4 CPY dp;C5 CMP dp;C6 DEC dp;C7 CMP [dp];C8 INY imp;C9 CMP immM;CA DEX imp;CB WAI imp;CC CPY abs;CD CMP abs;CE DEC abs;CF CMP long
D0 BNE rel;D1 CMP (dp),y;D2 CMP (dp);D3 CMP (sr),y;D4 PEI dp;D5 CMP dp,x;D6 DEC dp,x;D7 CMP [dp],y;D8 CLD imp;D9 CMP abs,y;DA PHX imp;DB STP imp;DC JML [abs];DD CMP abs,x;DE DEC abs,x;DF CMP long,x
E0 CPX immX;E1 SBC (dp,x);E2 SEP imm8;E3 SBC sr;E4 CPX dp;E5 SBC dp;E6 INC dp;E7 SBC [dp];E8 INX imp;E9 SBC immM;EA NOP imp;EB XBA imp;EC CPX abs;ED SBC abs;EE INC abs;EF SBC long
F0 BEQ rel;F1 SBC (dp),y;F2 SBC (dp);F3 SBC (sr),y;F4 PEA abs;F5 SBC dp,x;F6 INC dp,x;F7 SBC [dp],y;F8 SED imp;F9 SBC abs,y;FA PLX imp;FB XCE imp;FC JSR (abs,x);FD SBC abs,x;FE INC abs,x;FF SBC long,x
""")
LEN = {'imp':0,'acc':0,'imm8':1,'immM':None,'immX':None,'dp':1,'dp,x':1,'dp,y':1,'(dp)':1,'(dp,x)':1,'(dp),y':1,'[dp]':1,'[dp],y':1,'sr':1,'(sr),y':1,
       'abs':2,'abs,x':2,'abs,y':2,'(abs)':2,'(abs,x)':2,'[abs]':2,'long':3,'long,x':3,'rel':1,'rell':2,'mv':2}
def file_off(a):
    b = a >> 16
    if b >= 0xC0: return ((b - 0xC0) << 16) | (a & 0xffff)
    if 0x40 <= b < 0x80 and b not in (0x7e, 0x7f): return ((b - 0x40) << 16) | (a & 0xffff)
    if b < 0x40 or 0x80 <= b < 0xC0:  # SA-1 LoROM view: 00-3F -> chunks 0-1, 80-BF -> chunks 2-3
        if (a & 0xffff) >= 0x8000: return (0x200000 if b >= 0x80 else 0) + ((b & 0x3f) << 15) + (a & 0x7fff)
    return None
def dis(rom, addr, n=40, m=1, x=1, stop_rts=False, out=None):
    lines = []
    pc = addr
    for _ in range(n):
        fo = file_off(pc)
        if fo is None: break
        op = rom[fo]; mn, mode = OPS[op]
        L = LEN[mode]
        if mode == 'immM': L = 1 if m else 2
        if mode == 'immX': L = 1 if x else 2
        b = rom[fo + 1:fo + 1 + L]
        v = int.from_bytes(b, 'little') if L else 0
        bank = pc & 0xff0000
        if mode == 'imp' or mode == 'acc': arg = ''
        elif mode in ('imm8', 'immM', 'immX'): arg = '#$%0*X' % (2 * L, v)
        elif mode == 'rel': t = (pc + 2 + (v - 256 if v > 127 else v)) & 0xffff | bank; arg = '$%06X' % t
        elif mode == 'rell': t = (pc + 3 + (v - 65536 if v > 32767 else v)) & 0xffff | bank; arg = '$%06X' % t
        elif mode == 'mv': arg = '$%02X,$%02X' % (b[1], b[0])
        else:
            w = 2 * L
            s = '$%0*X' % (w, v)
            arg = mode.replace('dp', s).replace('abs', s).replace('long', s).replace('sr', s + ',s')
        line = '%02X:%04X  %-12s %s %s' % (pc >> 16, pc & 0xffff, ' '.join('%02X' % c for c in rom[fo:fo + 1 + L]), mn, arg)
        lines.append(line)
        if mn == 'REP': m = 0 if v & 0x20 else m; x = 0 if v & 0x10 else x
        if mn == 'SEP': m = 1 if v & 0x20 else m; x = 1 if v & 0x10 else x
        pc = (pc & 0xff0000) | ((pc + 1 + L) & 0xffff)
        if stop_rts and mn in ('RTS', 'RTL', 'RTI', 'JMP', 'JML', 'BRA', 'BRL'): break
    s = '\n'.join(lines)
    if out is None: print(s)
    return s
if __name__ == '__main__':
    rom = open(sys.argv[1], 'rb').read()
    a = int(sys.argv[2], 16); n = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    m = int(sys.argv[4]) if len(sys.argv) > 4 else 1; x = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    dis(rom, a, n, m, x)
