-- plays along with the movie. FILL sets the starting contents of the whole save chip at frame 0, before the game runs. Never presses a button, never writes later.
local R=[[C:\SMRPG\smrpg-factory-tas\play\]]; local D='CARTRAM'
local f=io.open(R..TAG..'.txt','w'); local function P(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end f:write(table.concat(t,' ')..'\n'); f:flush() end
if FILL~='FF' then if FILL=='00' then for i=0,0x7FFF do memory.write_u8(i,0,D) end else math.randomseed(tonumber(FILL)); for i=0,0x7FFF do memory.write_u8(i,math.random(0,255),D) end end end
local s={}; for _,a in ipairs{0,1,0x460,0x800,0x1000,0x1800,0x2000,0x7FFF} do s[#s+1]=string.format('%02X',memory.read_u8(a,D)) end
P('fill',FILL,'start frame',emu.framecount(),'movie',movie.mode(),'length',movie.length(),'from saveram',movie.startsfromsaveram(),'sample bytes',table.concat(s,' '))
local function b(a) return memory.read_u8(a,'SA1 IRAM') end; local last=''; local shots={[177100]=1,[183290]=1,[184240]=1,[185200]=1,[186500]=1,[187500]=1,[188070]=1,[191700]=1,[191805]=1}
while true do local n=emu.framecount(); local m=memory.read_u8(0xB,'WRAM'); if m==0xC0 or m==0xC3 then local r=(b(0x30)+256*b(0x31))..'/'..string.format('%02X',m); if r~=last and (n>170000 or n%50==0) then P('f'..n,'room/mode',r,'party',b(0x32),'coins',memory.read_u16_le(0x1F8AF,'WRAM')); last=r end end
 if n==183333 or n==184588 then P('f'..n,movie.getinputasmnemonic(n-1)) end
 if shots[n] then client.screenshot(R..TAG..'_'..n..'.png') end
 if movie.mode()=='FINISHED' or n>=movie.length() then P('END at',n,movie.mode(),'room',b(0x30)+256*b(0x31),'party',b(0x32),'LV',memory.read_u8(0x1F800,'WRAM')); break end
 emu.frameadvance() end
f:close(); client.exit()
