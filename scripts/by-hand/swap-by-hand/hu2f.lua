load(rd(R_..'swap2.lua'))(); load(rd(R_..'wide.lua'))(); math.randomseed(77)
function closeMenu() for i=1,4 do press('B',2,60); if mode()==0xC0 then break end end; fa(60+math.random(0,40)) end
function hv() local t={}; for s=1,4 do local b=(s-1)*0x800; t[#t+1]=first(s)==255 and '-' or string.format('%02X/%d',memory.read_u8(b+0x3D4,D),memory.read_u8(b+0x40A,D)) end return table.concat(t,' ') end
function per() return 6+2*math.random() end
function jumpU() local r=math.random(3,25); hold('Up',r); hold('Up B',math.random(6,12)); for i=1,120 do hold('Up',1); if mode()==0xC3 then break end end; fa(170); return mode()==0xC3 end
function cams() local t={}; for s=1,4 do local b=(s-1)*0x800; t[#t+1]=first(s)==255 and '-' or string.format('%02X.%02X%02X.%02X%02X',memory.read_u8(b+0x3D4,D),memory.read_u8(b+0x3D8,D),memory.read_u8(b+0x3D9,D),memory.read_u8(b+0x3E0,D),memory.read_u8(b+0x3E1,D)) end return table.concat(t,'  ') end
