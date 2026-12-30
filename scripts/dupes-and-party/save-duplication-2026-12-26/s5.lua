load(rd(R_..'mal.lua'))(); RM=96
card('lazy1.bin'); hopmenu(1,0); press('A',2,45); press('Up',2,20); press('A',2,150); P('O saved',ok(1),string.format('%02X',slot(1):byte(0x3D5)))
joypad.set({Reset=true}); emu.frameadvance(); title(); hopmenu(2,0); nav(LS,1); LS=1; press('A',2,45); press('Up',2,20); savestate.save(IO..'rdyL.State')
OLD=slot(1); hold('A',2); fa(60); NEW=slot(1); P('N saved',ok(1),string.format('%02X',NEW:byte(0x3D5)))
function at2(f,i) savestate.load(IO..'rdyL.State'); rawreset(f,i); fa(2); return ok(1) end
function kind() local s=slot(1); if s==OLD then return 'old' elseif s==NEW then return 'new' elseif not ok(1) then return 'empty' elseif s:byte(0x69)==0x21 and s:byte(0x480)==0x8C then return 'HIT' else return 'other' end end
local last; for i=9000,10400,20 do at2(2,i); local w=kind(); if w~=last then P(i,w); last=w end; if w=='HIT' and (i==9400 or i==9700 or i==10000) then local f=io.open(R_..'img/lz'..i..'.bin','wb'); f:write(sram(0,0x8000)); f:close() end end
math.randomseed(21); local C={}; local n=0; local T0=os.time()
while n<3000 and os.time()-T0<45 do n=n+1; local t=37.5+10*gauss()-16.64*math.random(); local f,i; if t<=0 then f,i=0,0 elseif t<16.64 then f,i=1,math.floor(t*700) elseif t<26.77 then f,i=2,math.floor(9050*(t-16.64)/10.13) elseif t<32.1 then f,i=2,math.floor(9200+(t-26.77)/0.002578*0.96) else f,i=2,12500 end
 local w; if f<2 then w='old' elseif i>=12500 then w='new' else at2(f,i); w=kind() end; C[w]=(C[w] or 0)+1 end
local s='' for k,v in pairs(C) do s=s..k..'='..v..' ' end; P('human-like tries',n,s)
