-- B: FORCED fight, party HP 1, die, Continue. What is kept?
local E3126=0x200000+memory.read_u16_le(0x200000+2*(3126-3072),"CARTROM")
ck("ckpt_025"); fa(5)
for i,v in ipairs{0x4A,180,0,0x25,0xFE} do memory.write_u8(E3126+i-1,v,"CARTROM") end
out("rom write", hexs("CARTROM",E3126,5))
local function st(t) out(t, string.format("L%d",room()),"coins",memory.read_u16_le(0x1F8AF,"WRAM"),"frog",memory.read_u16_le(0x1F8B3,"WRAM"),"item",hexs("WRAM",0x1F882,30),"gear",hexs("WRAM",0x1F864,6),"flag 7062",ev(0x7062),"L/exp",hexs("WRAM",0x1F800,12)) end
st("saved")
memory.write_u16_le(0x1F8AF,777,"WRAM"); memory.write_u16_le(0x1F8B3,55,"WRAM"); memory.write_u8(0x1F882+28,0x6B,"WRAM"); memory.write_u8(0x1F864+5,0x21,"WRAM"); memory.write_u16_le(0x1F80A,500,"WRAM")
for k=0,4 do memory.write_u16_le(0x1F801+0x14*k,1,"WRAM"); memory.write_u8(0x1F807+0x14*k,0,"WRAM") end; for _,k in ipairs{} do end
st("edited")
memory.write_u16_le(0x2000,960<<4,"SA1 BWRAM") memory.write_u16_le(0x2002,920<<4,"SA1 BWRAM") memory.write_u16_le(0x2004,0,"SA1 BWRAM"); fa(20); fa(12,"B")
local b=false; for i=1,300 do fa(1); if in_battle() then b=true break end end
out("battle",b)
local f0=emu.framecount()
while in_battle() and emu.framecount()-f0<9000 do press("B",2,8) for k=0,2 do end end
out("battle over after",emu.framecount()-f0, string.format("0B=%02X",w8(0x0B))); fa(120); shot("go1")
savestate.save(STATES.."gameover.State")
for i=1,60 do press(i%3==0 and "S" or "A",2,20); if i%6==0 and room()~=0 and not in_battle() and controllable() then break end end
shot("go2"); st("after continue")
