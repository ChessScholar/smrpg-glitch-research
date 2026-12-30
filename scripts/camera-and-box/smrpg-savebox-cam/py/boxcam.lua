load(rd(R_..'lib\\rec3.lua'))(); load(rd(R_..'r3\\lgf.lua'))(); LGF('boxcam.log');
local N={U='Up',D='Down',L='Left',R='Right'}; local cb=function(a) local v=memory.read_s16_le(a,'CARTRAM') return v end
local raw=function() return {cb(0x2000),cb(0x2002),cb(0x2004),cb(0x2120),cb(0x2122)} end
local sm=function(a,b) for i=1,5 do if a[i]~=b[i] then return false end end return true end
local fm=function(a) return string.format('%g,%g,%g cam %g,%g',a[1]/16,a[2]/16,a[3]/16,a[4]/16,a[5]/16) end
local r0
local function holdstop(k,mx) local p=raw(); local same=0; for i=1,(mx or 500) do hold(N[k],1); local q=raw(); if room()~=r0 or mode()~=0xC0 then return false end; if sm(p,q) then same=same+1 else same=0 end; p=q; if same>=10 then fa(3) return true end end return false end
for _,J in ipairs(JOBS) do local file,route,d,door=J[1],J[2],J[3],J[4]; savestate.load(R_..file); if J[5] then local t={}; for l in io.lines(R_..'r3\\r3b_lines.inp') do t[#t+1]=l:gsub('\r','') end; local f=emu.framecount(); while mode()~=0xC3 and emu.framecount()<f+700 do local n=emu.framecount()+1; PLAYL(t,n,n) end end; r0=room(); local rm=r0
 for i=1,30 do if mode()==0xC0 then break end; hold('B',4); fa(20) end; fa(60); local ok=true; local s=fm(raw())
 if door then for c in door[1]:gmatch('.') do if not holdstop(c) and room()~=rm then break end end; ok=room()~=rm; P('  out to',string.format('%03X',room())); for i=1,60 do fa(10); if mode()==0xC0 and i>14 then break end end
  for i=1,60 do hold(N[door[2]],5); if room()==rm then break end end; for i=1,40 do fa(10); if mode()==0xC0 and i>14 then break end end end
 P(string.format('%03X',rm),file,'start',s,'| at route start',fm(raw()))
 for c in route:gmatch('.') do if c:lower()==c then hold(N[c:upper()],12); fa(5) else local z=holdstop(c); P('   ',c,fm(raw()),string.format('%02X',mode())); if not z then ok=false break end end end
 if not ok or room()~=rm then P('  walk failed',string.format('%03X',room()),fm(raw())) else P('  end of route',fm(raw()))
  local b=memorysavestate.savecorestate(); local low,lz=nil,1e9; local L={}
  for w=0,60,4 do memorysavestate.loadcorestate(b); fa(w); hold(N[d],3); hold(N[d]..' B',4); local r; for i=1,75 do hold(N[d],1); if room()~=rm then break end; if mode()~=0xC0 then r=raw() break end end
   L[#L+1]=r and string.format('%d:%02X %g,%g',w,r[3]&255,r[4]/16,r[5]/16) or (w..':miss') end; memorysavestate.loadcorestate(b); memorysavestate.removestate(b); P('  '..table.concat(L,' | ')) end end
