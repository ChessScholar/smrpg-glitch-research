putsram(R_..'img\\015_016.bin'); on(); P('card',card()); loadslot(2); P(st()); fa(23); hopBlock(); move(1); press('A',2,45); press('Up',2,20); savestate.save(IO..'Q.State')
local L={}; local ON=false; local n2209=0
local function H(kind,a,t) local ok,e=pcall(function() return event[kind](function(addr,val) if ON then L[#L+1]={t,emu.totalexecutedcycles(),emu.framecount(),val} end end,a,t) end); if not ok then P('hook failed',t,tostring(e)) end end
H('onmemorywrite',0x00420C,'HDMAEN'); H('onmemorywrite',0xC3420C,'HDMAEN c3'); H('onmemorywrite',0x004200,'NMITIMEN'); H('onmemorywrite',0x002209,'SA1 irq msg')
H('onmemorywrite',0x400001,'byte 1'); H('onmemorywrite',0x4003C2,'byte 3C2'); H('onmemorywrite',0x4003C7,'byte 3C7'); H('onmemorywrite',0x400452,'byte 452'); H('onmemorywrite',0x4007FD,'byte 7FD')
pcall(function() event.onmemoryexecute(function() if ON then local r=emu.getregisters(); local k={}; for a,b in pairs(r) do k[#k+1]=a..'='..tostring(b) end; table.sort(k); L[#L+1]={'MVN start '..table.concat(k,' '),emu.totalexecutedcycles(),emu.framecount()} end end,0xC34C11,'mvn') end)
ON=true; local c0=emu.totalexecutedcycles(); hold('A',4); fa(4); ON=false
P('events',#L); local seen={}; for _,e in ipairs(L) do seen[e[1]:sub(1,9)]=(seen[e[1]:sub(1,9)] or 0)+1; if seen[e[1]:sub(1,9)]<=6 then P(' ',e[1],'val',e[4],'frame',e[3],'clk',e[2]-c0) end end
shot('save_menu')
