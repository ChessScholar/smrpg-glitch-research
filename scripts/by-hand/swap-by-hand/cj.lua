load(rd(R_..'hu2f.lua'))()
function camy() return memory.read_s16_le(0x2122,D) end
function camx() return memory.read_s16_le(0x2120,D) end
-- keys(i,air) gives the buttons for frame i after the room is up; returns the saved bytes
function trial(tag,slot,keys,L)
 savestate.load(IO..'L'..(L or slot)..'.State'); local lo,hi,x0,x1,lx,ly; local lz=false; local jf; local opened; local li=0
 for i=1,420 do local z=memory.read_u16_le(0x2004,D); if room()~=0 and mode()==0xC0 then local c,x=camy(),camx(); if z<16 then if not lz then li=i end; lz=true end; if lz then lo=math.min(lo or c,c); hi=math.max(hi or c,c); x0=math.min(x0 or x,x); x1=math.max(x1 or x,x) end; if lz and z>32 and not jf then jf=i end end
  if mode()==0xC3 and room()~=0 then opened=i break end; hold(keys(lz and i-li or -1,jf and i-jf),1) end
 if not opened then P(tag,'slot',slot,'NO MENU',li,jf,st()); return end
 local p=pos(); fa(170); press('A',2,45); press('Up',2,20); press('A',2,150); local b=(slot-1)*0x800; local s=''; for a=0x3D4,0x3E7 do s=s..string.format('%02X',memory.read_u8(b+a,D)) if a==0x3D7 or a==0x3DF then s=s..' ' end end
 P(string.format('%-26s 01%d  land %d jump %d menu %d pos %s cam y %d..%d x %d..%d saved %s',tag,slot==1 and 6 or 5,li,jf or -1,opened,p,lo,hi,x0,x1,s)) end
