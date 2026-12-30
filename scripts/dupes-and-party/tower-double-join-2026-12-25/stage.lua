-- real tries from a card file until a hit. buttons and Resets only after the card is in. CARDF, OUTF, TG, LO, HI, SEED, LIM
load(rd(R_..'d.lua'))(); math.randomseed(SEED); local t0=os.time(); local T0=fr()
if not CONT then putcard(CARDF) else putcard(CARDF) end
local n=0; local seq=''
local function jump(s) for k=1,6 do local h=lj(s,2); if h>=0 then return h%256 end; plainreset() end end
while os.time()-t0<LIM do n=n+1; local h=jump(2); nav(2,1); fa(math.random(0,20)); press('A',2,45); press('Up',2,20); fa(math.random(0,30)); local oh=memory.read_u8(0x3D4,D)
 local t=LO+(HI-LO)*math.random(); local f,k=when2(t); rawreset(f,k); title(); local v=verdict(); seq=seq..string.format('%s(%02X/%02X %.2f) ',v,oh,h or 0,t)
 if v=='HIT' then local g=io.open(R_..OUTF,'wb'); g:write(sram(0,0x8000)); g:close(); P('DONE HIT try',n,'frames',fr()-T0,seq); return end
 if v~='early' then local s=first(3)~=255 and 3 or 4; jump(s); store(1); plainreset() end end
local g=io.open(R_..OUTF,'wb'); g:write(sram(0,0x8000)); g:close(); P('no hit yet',n,seq)
