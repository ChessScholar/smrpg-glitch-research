-- read-only watcher: never presses a button, only writes down what the movie does
local TAG=TAG or 'w'; local R=[[C:\SMRPG\smrpg-anycart-tas\play\]]
local f=io.open(R..TAG..'.txt','w'); local function P(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end f:write(table.concat(t,' ')..'\n'); f:flush() end
local function ff() local n=0; for i=0,0x1FFF do if memory.read_u8(i,'CARTRAM')==255 then n=n+1 end end return n end
P('start frame',emu.framecount(),'movie',movie.isloaded(),movie.mode(),movie.filename(),'length',movie.length(),'startsfromsaveram',movie.startsfromsaveram(),'FF bytes in the 4 slots',ff())
local last=""; local S0=S0 or 61200; local SE=SE or 10
while true do local n=emu.framecount(); local r=(memory.read_u8(0x30,'SA1 IRAM')+256*memory.read_u8(0x31,'SA1 IRAM'))..'/'..string.format('%02X',memory.read_u8(0xB,'WRAM'))
 if r~=last then P('f'..n,'room/mode',r,'LV',memory.read_u8(0x1F800,'WRAM'),'party',memory.read_u8(0x32,'SA1 IRAM')); last=r end
 if n>=S0 and n%SE==0 then client.screenshot(R..TAG..'_'..n..'.png') end
 if movie.mode()=='FINISHED' or n>=movie.length() then P('END at',n,movie.mode(),'room',r); client.screenshot(R..TAG..'_end.png'); break end
 emu.frameadvance() end
f:close(); client.exit()
