-- fast helpers for the second movie, on top of the recorder
function T(s) P(s,'f'..emu.framecount(),st()) end
function wi(n) for k=0,(n or 900) do if idle() then return k end; fa(1) end return -1 end
function mashf(c,n) for k=0,n do if c() then return k end; hold(k%4<2 and 'A' or '',1) end return -1 end
function mvq(d,n) local a=loc(); for i=1,(n or 60) do hold(d,2); fa(2); if loc()~=a then return loc() end end return 'no move' end
function mapin(n) for i=1,(n or 90) do hold('A',2); fa(2); if mode()~=0xC3 then break end end; for i=1,600 do if mode()==0xC0 and idle() then return i end; fa(1) end return -1 end
function mapwait(n) for i=1,(n or 400) do if mode()==0xC3 then return i end; fa(1) end return -1 end
function rows(k,n) for i=1,n do local a=w8(0x92A); for t=1,30 do hold(k,1); if w8(0x92A)~=a then break end end; fa(1) end return w8(0x92A) end
function toblock() local n=0; while memory.read_u16_le(0x2000,D)/16>48.5 and n<90 do hold('Up Left',1); n=n+1 end end
-- jump into the block, wait for the save menu
function hopM() hopQ(); fa(114) end
function outmenu(n) local k=0; while mode()~=0xC0 and k<(n or 900) do k=k+1; hold(k>8 and k%4<2 and 'B' or '',1) end; local w=wi(); return k..'+'..w end
function pushY(k,n) local r=room(); for i=1,n do hold(k..' Y',1); if room()~=r or mode()==0xC3 then return true end end return false end
KEYS={R='Right',U='Up',L='Left',D='Down',A='A'}
function maps(s) local o={loc()}; for d in s:gmatch('.') do mvq(KEYS[d],150); o[#o+1]=loc() end; P(' map',s,table.concat(o,'>'),'f'..emu.framecount(),'mode',string.format('%02X',mode())) end
