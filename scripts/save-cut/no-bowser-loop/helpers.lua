R_=[[C:\SMRPG\smrpg-hunt-realreset\]]
D='CARTRAM'
function fa(n) for i=1,(n or 1) do emu.frameadvance() end end
function hold(k,n) local t={}; for w in k:gmatch('%S+') do t['P1 '..w]=true end for i=1,n do joypad.set(t); emu.frameadvance() end end
function press(k,h,w) hold(k,h or 2); fa(w or 20) end
function sram(a,n) local t={}; for i=0,n-1 do t[#t+1]=string.char(memory.read_u8(a+i,D)) end return table.concat(t) end
function putsram(p) local s=rd(p); for i=1,#s do memory.write_u8(i-1,s:byte(i),D) end end
function ir(a) return memory.read_u8(a,'SA1 IRAM') end
function room() return ir(0x30)+256*ir(0x31) end
function party() local n=ir(0x32); local s='n'..n..':' for i=0,4 do s=s..ir(0x33+i)..',' end return s end
function pos() local o={} for i=0,4,2 do o[#o+1]=math.floor(memory.read_u16_le(0x2000+i,D)/16) end return table.concat(o,',') end
function flag(a,b) return (math.floor(memory.read_u8(0x3000+a-0x7000,D)/2^b))%2 end
function coins() return memory.read_u16_le(0x1F8AF,'WRAM') end
function mode() return memory.read_u8(0xB,'WRAM') end
function st() return 'room '..room()..' '..party()..' pos '..pos()..' mode '..string.format('%02X',mode())..' 7062.2='..flag(0x7062,2)..' coins '..coins()..' f'..emu.framecount() end
function shot(n) client.screenshot(IO..n..'.png') end
function setbytes(o,n) OLD=o; NEW=n end
-- where does the new part end? returns lo,hi (cut can be anywhere in lo..hi because equal bytes hide it) or BAD
function cutof(s) local lo,hi=0,0x7FE; local bad
  for j=1,0x7FE do local a,o,n=s:byte(j),OLD:byte(j),NEW:byte(j); if o~=n then if a==n then if hi<0x7FE then bad=bad or j-1 end lo=j elseif a==o then if hi==0x7FE then hi=j-1 end else bad=bad or j-1 end end end
  if bad then return string.format('BAD@%X',bad) end return string.format('%X-%X',lo,hi) end
-- run frames up to fr-1 with A held, then reset after n instructions of frame fr
function resetat(state,fr,n) savestate.load(IO..state); if fr>1 then hold('A',fr-1) end
  joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
local b=load(rd(R_..'boot.lua')); b()
local b2=load(rd(R_..'swap.lua')); b2()
local b3=load(rd(R_..'chain.lua')); b3()
local b4=load(rd(R_..'flow.lua')); b4()
local b5=load(rd(R_..'fb.lua')); b5()
local b6=load(rd(R_..'inn.lua')); b6()
local b7=load(rd(R_..'pair2.lua')); b7()
local b8=load(rd(R_..'early.lua')); b8()
