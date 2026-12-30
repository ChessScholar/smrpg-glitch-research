D='CARTRAM'; LOG=io.open(R..'out\\'..TAG..'.txt','w')
function P(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end LOG:write(table.concat(t,' ')..'\n'); LOG:flush() end
function rd(p) local f=io.open(p,'rb'); local s=f:read('*a'); f:close(); return s end
function wr(p,s) local f=io.open(p,'wb'); f:write(s); f:close() end
function fa(n) for i=1,(n or 1) do emu.frameadvance() end end
function hold(k,n) local t={}; for w in k:gmatch('%S+') do t['P1 '..w]=true end for i=1,n do joypad.set(t); emu.frameadvance() end end
function press(k,h,w) hold(k,h or 2); fa(w or 20) end
function sram(a,n) local t={}; for i=0,n-1 do t[#t+1]=string.char(memory.read_u8(a+i,D)) end return table.concat(t) end
function ir(a) return memory.read_u8(a,'SA1 IRAM') end
function w8(a) return memory.read_u8(a,'WRAM') end
function hex(a,n) local s='' for i=0,n-1 do s=s..string.format('%02X',w8(a+i)) end return s end
function party() local n=ir(0x32); local s='n'..n..':' for i=0,4 do s=s..ir(0x33+i)..',' end return s end
function flag(a,b) return (math.floor(memory.read_u8(0x3000+a-0x7000,D)/2^b))%2 end
function pos() local o={} for i=0,4,2 do o[#o+1]=math.floor(memory.read_u16_le(0x2000+i,D)/16) end return table.concat(o,',') end
function st() return string.format('room %X mode %02X swapflag %d f%d ',ir(0x30)+256*ir(0x31),w8(0xB),flag(0x7062,2),emu.framecount())..party()..' pos '..pos() end
function shot(n) client.screenshot(R..'out\\'..TAG..'_'..n..'.png') end
function title() for i=1,16 do fa(70); if i>3 then press('Start',2,1) end end end
