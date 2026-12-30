# who is in the party at each join, and which rooms use the scripts that set $7043.0 in room 202 / arm event 1331
import smrpg_events as E, struct, ctx
b=ctx.rom.b
def refs(want):
    h=[]
    for lv in range(510):
        p,q=struct.unpack_from('<HH',b,0x20E000+2*lv); i=0x200000+p+3; e=0x200000+q
        en=struct.unpack_from('<H',b,0x200000+p+1)[0]&0xFFF
        if en in want: h.append((lv,'entrance',en))
        while i<e:
            v=b[i]|b[i+1]<<8
            if v&0xFFF in want: h.append((lv,'floor',v&0xFFF))
            i+=6 if v&0x8000 else 5
    return h
print('L202 fields:'); p,q=struct.unpack_from('<HH',b,0x20E000+2*202); en=struct.unpack_from('<H',b,0x200000+p+1)[0]&0xFFF; print(' entrance',en,'fields',b[0x200000+p+3:0x200000+q].hex(' '))
for ev in {en,1331}:
    ops=E.decode_event(ctx.rom,ev)[2]
    print(ev,[('%06X'%o['off'],o['raw'][:10]) for o in ops if o['raw'][:2] in('a0','a1','a2','a4','a5','d8','d9','da','dc','dd','de','d0','d1','fe','68')][:26])
print('rooms using the join/leave events:',refs({331,668,720,729,2288,2366,2448,3090}))
warps=sorted({i for i in range(4096) for o in E.decode_event(ctx.rom,i)[2] if o['raw'][:2]=='68' and (int(o['raw'][2:4],16)|(int(o['raw'][4:6],16)&1)<<8)==202}); print('scripts that warp to 202:',warps, refs(set(warps)))
