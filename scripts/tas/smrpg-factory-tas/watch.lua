-- read-only watcher: never presses a button, only writes down what the movie does
local TAG=TAG or 'w'; local R=[[C:\SMRPG\smrpg-factory-tas\play\]]
local f=io.open(R..TAG..'.txt','w'); local function P(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end f:write(table.concat(t,' ')..'\n'); f:flush() end
local function ff() local n=0; for i=0,0x1FFF do if memory.read_u8(i,'CARTRAM')==255 then n=n+1 end end return n end
P('start frame',emu.framecount(),'movie',movie.isloaded(),movie.mode(),movie.filename(),'length',movie.length(),'startsfromsaveram',movie.startsfromsaveram(),'FF bytes in the 4 slots',ff())
local last=''; local shots={[17300]=1,[18150]=1,[18300]=1,[18900]=1,[21200]=1,[22020]=1,[22380]=1,[22540]=1}
while true do local n=emu.framecount(); local r=(memory.read_u8(0x30,'SA1 IRAM')+256*memory.read_u8(0x31,'SA1 IRAM'))..'/'..string.format('%02X',memory.read_u8(0xB,'WRAM'))
 if r~=last then P('f'..n,'room/mode',r,'LV',memory.read_u8(0x1F800,'WRAM')); last=r end
 if n>=17364 and n<=17367 then P('f'..n,movie.getinputasmnemonic(n),'slot1 455',string.format('%02X',memory.read_u8(0x455,'CARTRAM'))) end
 if shots[n] then client.screenshot(R..TAG..'_'..n..'.png') end
 if movie.mode()=='FINISHED' or n>=movie.length() then P('END at',n,movie.mode(),'room',r,'LV',memory.read_u8(0x1F800,'WRAM')); break end
 emu.frameadvance() end
f:close(); client.exit()
