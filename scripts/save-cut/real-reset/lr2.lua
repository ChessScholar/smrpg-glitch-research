-- A on frame 4; combo (nothing else held) from frame k for len frames. Logs when the combo check and the copy run.
local CHK,CPY=CHK or 0xC06A65,CPY or 0xC34C16; local log,seen={},{}
local cur=0; local function note(t) local k=cur..t; if not seen[k] then seen[k]=0; log[#log+1]=k end seen[k]=seen[k]+1 end
local i1=event.on_bus_exec(function() note(' check') end,CHK); local i2=event.on_bus_exec(function() note(' copy') end,CPY)
local combo={['P1 L']=true,['P1 R']=true,['P1 Start']=true,['P1 Select']=true}
local function r(k,len) savestate.load(IO..'yes.State'); log={};seen={}
 for i=1,30 do cur=i; if i>=k and i<k+len and i~=4 then joypad.set(combo) elseif i==4 then joypad.set({['P1 A']=true}) end emu.frameadvance() end
 return string.format('k%d len%d cut %s mode %02X',k,len,cutof(sram(0,0x7FE)),mode()) end
P(r(99,1)); for _,x in ipairs(log) do if tonumber(x:match('^%d+'))<=10 then P('  frame '..x..' x'..seen[x]) end end
for k=1,9 do P(r(k,20),r(k,1)) end
event.unregisterbyid(i1); event.unregisterbyid(i2)
