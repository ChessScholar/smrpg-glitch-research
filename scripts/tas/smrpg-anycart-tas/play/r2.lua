TAG='r2'; ST='tZ_7800'; AD={0x2F3B,0x2F3D}; S0=7800; TE=8237
-- rdr.lua: who reads / writes BW-RAM offsets AD between S0 and TE (all mirrors)
local R=[[C:\SMRPG\smrpg-anycart-tas\]]; local f=io.open(R..'play\\'..TAG..'.txt','w'); local function P(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end f:write(table.concat(t,' ')..'\n'); f:flush() end
local ORDER={'Up','Down','Left','Right','Select','Start','Y','B','X','A','L','R'}; local LL={}; for l in io.lines(R..'pw45.inp') do LL[#LL+1]=l:sub(11,22) end
local function play(n) local t={}; local b=LL[n]; for i=1,12 do if b:sub(i,i)~='.' then t['P1 '..ORDER[i]]=true end end; joypad.set(t); emu.frameadvance() end
savestate.load(R..'play\\st_'..ST..'.State'); local C=0
local function reg() local r=emu.getregisters(); return string.format('PC=%06X A=%X X=%X Y=%X S=%X D=%X B=%X P=%X',r.PC,r.A,r.X,r.Y,r.S,r.D,r.B,r.P) end
for _,a in ipairs(AD) do local ms={0x400000+a}; if a>=0x2000 and a<0x4000 then ms[#ms+1]=0x4000+a; ms[#ms+1]=0x7E4000+a end; ms[#ms+1]=0x406000+a-0x2000; for b=0,3 do end
 for _,m in ipairs(ms) do event.on_bus_read(function(ad,v) C=C+1; if C<80 then P(emu.framecount(),'R',string.format('%X',m),v,reg()) end end,m); event.on_bus_write(function(ad,v) C=C+1; if C<80 then P(emu.framecount(),'W',string.format('%X',m),v,reg()) end end,m) end end
for n=S0+1,TE do play(n) end; P('END',C); f:close(); client.exit()
