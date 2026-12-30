load(rd(R_..'hu2f.lua'))(); load(rd(R_..'rt_a.lua'))(); math.randomseed(SEED)
local function log(s) local f=io.open(R_..LOG,'a'); f:write(s..'\n'); f:close() end
function sums() local s=memory.read_bytes_as_array(0,0x7FE,D); local t=0; for i=1,0x7FC do t=t+s[i] end; return (0xFFFF-t%65536)==s[0x7FD]+256*s[0x7FE], s[0x3C3], math.floor(s[0x453]/4)%2 end
function class() local ok,z,sw=sums(); if not ok then return 'erased' elseif z==4 then return 'early' elseif sw==1 then return 'HIT' else return 'late' end end
if SETUP then for i=0,7 do setup(i) end end
local t0=os.time(); local seen={}; local J=0
while J<N and os.time()-t0<TMAX do local i=math.random(0,7); savestate.load(IO..'fs'..i..'.State'); local h=humanhop('one',SDJ)
 if h<0 then log('nohop card '..i) else J=J+1; nav(2,1); fa(math.random(0,20)); press('A',2,45); press('Up',2,20); fa(math.random(0,30)); local oh=memory.read_u8(0x3D4,D); savestate.save(IO..'ra.State'); local c={}; local hits=''
  for k=1,M do savestate.load(IO..'ra.State'); local t=MEAN+SD*gauss()-16.64*math.random(); local f,n=when2(t); rawreset(f,n); fa(2); local r=class(); c[r]=(c[r] or 0)+1
   if r=='HIT' then hits=hits..string.format(' %.3f',t) end
   if (seen[r] or 0)<(r=='HIT' and 4 or 2) then seen[r]=(seen[r] or 0)+1; title(); local e=first(1)==255; local z,sw=memory.read_u8(0x3C2,D),math.floor(memory.read_u8(0x452,D)/4)%2; log(string.format('BOOTCHECK %s at %.2f ms: slot 1 %s party %d swap %d',r,t,e and 'erased' or 'there',z,sw)); if r=='HIT' then loadslot(1); press('X',3,100); shot('rh'..seen[r]); log('  loaded '..st()) end end end
  log(string.format('jump card %d heights %02X/%02X early %d erased %d HIT %d late %d%s',i,oh,h,c.early or 0,c.erased or 0,c.HIT or 0,c.late or 0,hits)) end end
P('jumps',J,'secs',os.time()-t0)
